
from passenger import Passenger
from fare import Fare


class GeneralPassenger(Passenger, Fare):

    def __init__(self, passenger_id, passenger_name, age, gender, phone_number):
        super().__init__(
            passenger_id,
            passenger_name,
            age,
            gender,
            phone_number
        )

    def calculate_fare(self, ticket_price):
        return ticket_price
