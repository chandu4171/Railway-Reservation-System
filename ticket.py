
class Ticket:

    def __init__(self, ticket_id, passenger_id, train_number, ticket_price):
        self.ticket_id = ticket_id
        self.passenger_id = passenger_id
        self.train_number = train_number
        self.ticket_price = ticket_price
        self.status = "Confirmed"

    def display_ticket_details(self):
        print("Ticket ID:", self.ticket_id)
        print("Passenger ID:", self.passenger_id)
        print("Train Number:", self.train_number)
        print("Ticket Price:", self.ticket_price)
        print("Ticket Status:", self.status)
