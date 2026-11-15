import os
import mysql.connector


class Database:

    def __init__(self):

        self.connection = mysql.connector.connect(
            host="127.0.0.1",
            port=3306,
            user="root",
            password=os.getenv("RAILWAY_DB_PASSWORD"),
            database="railway_reservation",
            use_pure=True,
            connection_timeout=5
        )

        self.cursor = self.connection.cursor()

        print("Database connected successfully!")

    def insert_train(self, train):

        query = """
        INSERT INTO trains
        (train_number, train_name, source, destination,
        total_seats, available_seats, ticket_price)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE
        train_name = VALUES(train_name),
        source = VALUES(source),
        destination = VALUES(destination),
        total_seats = VALUES(total_seats),
        ticket_price = VALUES(ticket_price)
        """

        values = (
            train.train_number,
            train.train_name,
            train.source,
            train.destination,
            train.total_seats,
            train.available_seats,
            train.ticket_price
        )

        self.cursor.execute(query, values)
        self.connection.commit()

        print("Train saved successfully!")

    def insert_passenger(self, passenger):

        query = """
        INSERT INTO passengers
        (passenger_id, passenger_name, age, gender, phone_number)
        VALUES (%s, %s, %s, %s, %s)
        ON DUPLICATE KEY UPDATE
        passenger_name = VALUES(passenger_name),
        age = VALUES(age),
        gender = VALUES(gender),
        phone_number = VALUES(phone_number)
        """

        values = (
            passenger.passenger_id,
            passenger.passenger_name,
            passenger.age,
            passenger.gender,
            passenger.phone_number
        )

        self.cursor.execute(query, values)
        self.connection.commit()

        print("Passenger saved successfully!")

    def insert_ticket(self, ticket):

        query = """
        INSERT INTO tickets
        (ticket_id, passenger_id, train_number, ticket_price, status)
        VALUES (%s, %s, %s, %s, %s)
        """

        values = (
            ticket.ticket_id,
            ticket.passenger_id,
            ticket.train_number,
            ticket.ticket_price,
            ticket.status
        )

        self.cursor.execute(query, values)
        self.connection.commit()

        print("Ticket saved successfully!")

    def update_seats(self, train):

        query = """
        UPDATE trains
        SET available_seats = %s
        WHERE train_number = %s
        """

        values = (train.available_seats, train.train_number)

        self.cursor.execute(query, values)
        self.connection.commit()

    def update_ticket_status(self, ticket):

        query = """
        UPDATE tickets
        SET status = %s
        WHERE ticket_id = %s
        """

        values = (ticket.status, ticket.ticket_id)

        self.cursor.execute(query, values)
        self.connection.commit()
