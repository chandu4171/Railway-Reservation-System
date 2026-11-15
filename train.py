
class Train:

    def __init__(self, train_number, train_name, source, destination, total_seats, ticket_price):
        self.train_number = train_number
        self.train_name = train_name
        self.source = source
        self.destination = destination
        self.total_seats = total_seats
        self.available_seats = total_seats
        self.ticket_price = ticket_price

    def display_train_details(self):
        print("Train Number:", self.train_number)
        print("Train Name:", self.train_name)
        print("Source:", self.source)
        print("Destination:", self.destination)
        print("Total Seats:", self.total_seats)
        print("Available Seats:", self.available_seats)
        print("Ticket Price:", self.ticket_price)

    def search_train(self, source, destination):

        if (self.source.lower() == source.lower() and
                self.destination.lower() == destination.lower()):

            print("Train Found!")
            self.display_train_details()

        else:
            print("No train available for this route.")
