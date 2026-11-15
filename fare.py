
from abc import ABC, abstractmethod


class Fare(ABC):

    @abstractmethod
    def calculate_fare(self, ticket_price):
        pass
