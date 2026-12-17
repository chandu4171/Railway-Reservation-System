
from flask import Flask, render_template, request
import mysql.connector
import os
import re

app = Flask(__name__)


# Database connection
def get_database_connection():
    print("DB HOST:", os.getenv("RAILWAY_DB_HOST"))
    print("DB PORT:", os.getenv("RAILWAY_DB_PORT"))
    print("DB NAME:", os.getenv("RAILWAY_DB_NAME"))
    print("DB USER:", os.getenv("RAILWAY_DB_USER"))

    return mysql.connector.connect(
        host=os.getenv("RAILWAY_DB_HOST"),
        port=int(os.getenv("RAILWAY_DB_PORT", "4000")),
        user=os.getenv("RAILWAY_DB_USER"),
        password=os.getenv("RAILWAY_DB_PASSWORD"),
        database=os.getenv("RAILWAY_DB_NAME"),
        ssl_ca=os.path.join(os.path.dirname(__file__), "ca.pem"),
        ssl_verify_cert=True,
        connection_timeout=10
    )


# Home page
@app.route("/")
def home():

    connection = get_database_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT station_name FROM stations ORDER BY station_name"
    )

    stations = [row[0] for row in cursor.fetchall()]

    cursor.close()
    connection.close()

    return render_template("index.html", stations=stations)


# Search trains
@app.route("/search", methods=["POST"])
def search_trains():

    source = request.form.get("source")
    destination = request.form.get("destination")
    journey_date = request.form.get("journey_date")

    if not source or not destination or not journey_date:
        return "Please select source, destination and journey date.", 400

    if source == destination:
        return "Source and destination cannot be the same.", 400

    station_mapping = {
        "Hyderabad Deccan": "Hyderabad",
        "Vijayawada Junction": "Vijayawada",
        "Chennai Central": "Chennai",
        "Visakhapatnam": "Visakhapatnam"
    }

    db_source = station_mapping.get(source, source)
    db_destination = station_mapping.get(destination, destination)

    connection = get_database_connection()
    cursor = connection.cursor(dictionary=True)

    query = """
        SELECT train_number, train_name, source, destination,
               available_seats, ticket_price
        FROM trains
        WHERE source = %s
        AND destination = %s
        AND available_seats > 0
    """

    cursor.execute(query, (db_source, db_destination))

    trains = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template(
        "search_results.html",
        trains=trains,
        source=source,
        destination=destination,
        journey_date=journey_date
    )


# Booking page
@app.route("/book", methods=["GET"])
def booking():

    train_number = request.args.get("train_number")
    journey_date = request.args.get("journey_date")

    connection = get_database_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute(
        "SELECT * FROM trains WHERE train_number = %s",
        (train_number,)
    )

    train = cursor.fetchone()

    cursor.close()
    connection.close()

    if not train:
        return "Train not found!", 404

    return render_template(
        "booking.html",
        train=train,
        journey_date=journey_date
    )


# Confirm ticket booking
@app.route("/confirm_booking", methods=["POST"])
def confirm_booking():

    # Get passenger details
    passenger_name = (request.form.get("passenger_name") or "").strip()
    age = request.form.get("age")
    gender = request.form.get("gender")
    phone_number = request.form.get("phone_number")
    train_number = request.form.get("train_number")
    journey_date = request.form.get("journey_date")

    # Passenger name validation
    if not passenger_name:
        return "Passenger name cannot be empty!", 400

    if not re.fullmatch(r"[A-Za-z ]+", passenger_name):
        return "Invalid passenger name! Please enter alphabets only.", 400

    # Database connection
    connection = get_database_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        connection.start_transaction()

        cursor.execute(
            """
            SELECT train_number, train_name, available_seats, ticket_price
            FROM trains
            WHERE train_number = %s
            FOR UPDATE
            """,
            (train_number,)
        )

        train = cursor.fetchone()

        if not train or train["available_seats"] <= 0:
            connection.rollback()
            return "Sorry! No seats are available.", 400

        # Insert passenger details
        cursor.execute(
            """
            INSERT INTO passengers
            (passenger_name, age, gender, phone_number)
            VALUES (%s, %s, %s, %s)
            """,
            (passenger_name, age, gender, phone_number)
        )

        passenger_id = cursor.lastrowid

        # Insert ticket details
        cursor.execute(
            """
            INSERT INTO tickets
            (passenger_id, train_number, ticket_price, status, journey_date)
            VALUES (%s, %s, %s, %s, %s)
            """,
            (
                passenger_id,
                train_number,
                train["ticket_price"],
                "Booked",
                journey_date
            )
        )

        ticket_id = cursor.lastrowid

        # Update available seats
        cursor.execute(
            """
            UPDATE trains
            SET available_seats = available_seats - 1
            WHERE train_number = %s
            """,
            (train_number,)
        )

        connection.commit()

        return f"""
        <h1>Booking Successful!</h1>
        <p>Ticket ID: {ticket_id}</p>
        <p>Passenger Name: {passenger_name}</p>
        <p>Train: {train['train_name']}</p>
        <p>Journey Date: {journey_date}</p>
        <p>Ticket Price: ₹{train['ticket_price']}</p>
        <a href="/tickets">View Your Ticket</a>
        <br><br>
        <a href="/">Back to Home</a>
        """

    except Exception as error:
        connection.rollback()
        return f"Booking failed: {error}", 500

    finally:
        cursor.close()
        connection.close()


# View ticket using Ticket ID
@app.route("/tickets", methods=["GET", "POST"])
def view_tickets():

    if request.method == "GET":
        return render_template(
            "tickets.html",
            tickets=[],
            error=None
        )

    ticket_id = request.form.get("ticket_id", "").strip()

    if not ticket_id.isdigit():
        return render_template(
            "tickets.html",
            tickets=[],
            error="Please enter a valid Ticket ID."
        )

    connection = get_database_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        query = """
            SELECT
                t.ticket_id,
                p.passenger_name,
                p.age,
                p.gender,
                p.phone_number,
                tr.train_name,
                tr.train_number,
                tr.source,
                tr.destination,
                t.journey_date,
                t.ticket_price,
                t.status
            FROM tickets t
            JOIN passengers p
                ON t.passenger_id = p.passenger_id
            JOIN trains tr
                ON t.train_number = tr.train_number
            WHERE t.ticket_id = %s
        """

        cursor.execute(query, (int(ticket_id),))
        ticket = cursor.fetchone()

        if not ticket:
            return render_template(
                "tickets.html",
                tickets=[],
                error="Ticket not found. Please check your Ticket ID."
            )

        return render_template(
            "tickets.html",
            tickets=[ticket],
            error=None
        )

    finally:
        cursor.close()
        connection.close()


# Cancel booked ticket
@app.route("/cancel_ticket", methods=["POST"])
def cancel_ticket():

    ticket_id = request.form.get("ticket_id")

    connection = get_database_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        connection.start_transaction()

        cursor.execute(
            """
            SELECT ticket_id, train_number, status
            FROM tickets
            WHERE ticket_id = %s
            FOR UPDATE
            """,
            (ticket_id,)
        )

        ticket = cursor.fetchone()

        if not ticket:
            connection.rollback()
            return "Ticket not found!", 404

        if ticket["status"] != "Booked":
            connection.rollback()
            return "This ticket is already cancelled!", 400

        cursor.execute(
            """
            SELECT total_seats, available_seats
            FROM trains
            WHERE train_number = %s
            FOR UPDATE
            """,
            (ticket["train_number"],)
        )

        train = cursor.fetchone()

        if not train:
            connection.rollback()
            return "Train not found!", 404

        if train["available_seats"] >= train["total_seats"]:
            connection.rollback()
            return "Seat count cannot be restored!", 400

        # Update ticket status
        cursor.execute(
            """
            UPDATE tickets
            SET status = 'Cancelled'
            WHERE ticket_id = %s
            """,
            (ticket_id,)
        )

        # Restore available seat
        cursor.execute(
            """
            UPDATE trains
            SET available_seats = available_seats + 1
            WHERE train_number = %s
            """,
            (ticket["train_number"],)
        )

        connection.commit()

        return f"""
        <h1>Ticket Cancelled Successfully!</h1>
        <p>Ticket ID: {ticket_id}</p>
        <p>Your seat has been restored.</p>
        <a href="/tickets">View Tickets</a>
        <br><br>
        <a href="/">Back to Home</a>
        """

    except Exception as error:
        connection.rollback()
        return f"Cancellation failed: {error}", 500

    finally:
        cursor.close()
        connection.close()


# Run Flask application locally
if __name__ == "__main__":

    try:
        print("Testing database connection...")
        connection = get_database_connection()
        print("DATABASE CONNECTED SUCCESSFULLY!")
        connection.close()

    except Exception as e:
        print("DATABASE ERROR:", repr(e))

    app.run(host="127.0.0.1", port=5055, debug=True)
