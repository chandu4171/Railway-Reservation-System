
from passenger import Passenger
from fare import Fare


class SeniorPassenger(Passenger, Fare):

    def __init__(self, passenger_id, passenger_name, age, gender, phone_number):
        super().__init__(
            passenger_id,
            passenger_name,
            age,
            gender,
            phone_number
        )

    def calculate_discount(self, ticket_price):
        return ticket_price * 0.20

    def calculate_fare(self, ticket_price):
        discount = self.calculate_discount(ticket_price)
        return ticket_price - discount

