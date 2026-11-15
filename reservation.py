
from ticket import Ticket


class Reservation:

    pnr_counter = 100000

    def __init__(self, database):
        self.bookings = []
        self.database = database

        self.database.cursor.execute(
            "SELECT MAX(ticket_id) FROM tickets"
        )

        result = self.database.cursor.fetchone()

        if result[0] is not None:
            Reservation.pnr_counter = result[0]

    def book_ticket(self, train, passenger):

        if train.available_seats > 0:

            train.available_seats -= 1

            Reservation.pnr_counter += 1
            pnr = Reservation.pnr_counter

            ticket = Ticket(
                pnr,
                passenger.passenger_id,
                train.train_number,
                train.ticket_price
            )

            self.bookings.append(ticket)

            self.database.insert_ticket(ticket)

            self.database.update_seats(train)

            print("Ticket booked successfully!")
            print("PNR Number:", pnr)

        else:
            print("Sorry! No seats available.")

    def display_bookings(self):

        for ticket in self.bookings:
            ticket.display_ticket_details()

    def cancel_ticket(self, pnr, train):

        for ticket in self.bookings:

            if ticket.ticket_id == pnr and ticket.status == "Confirmed":

                if ticket.train_number == train.train_number:

                    ticket.status = "Cancelled"
                    train.available_seats += 1

                    self.database.update_ticket_status(ticket)
                    self.database.update_seats(train)

                    print("Ticket cancelled successfully!")
                    print("PNR Number:", pnr)
                    return

        print("Invalid PNR or ticket already cancelled.")

    def check_seat_availability(self, train):

        if train.available_seats > 0:
            print("Seats Available:", train.available_seats)
        else:
            print("Sorry! No seats available.")

    def calculate_fare(self, train, number_of_tickets):

        total_fare = train.ticket_price * number_of_tickets

        print("Ticket Price:", train.ticket_price)
        print("Number of Tickets:", number_of_tickets)
        print("Total Fare:", total_fare)

    def calculate_senior_fare(self, train, passenger):

        final_fare = passenger.calculate_fare(train.ticket_price)

        print("Original Fare:", train.ticket_price)
        print("Final Fare:", final_fare)
