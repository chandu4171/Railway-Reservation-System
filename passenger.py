
class Passenger:

    def __init__(self, passenger_id, passenger_name, age, gender, phone_number):
        self.__passenger_id = passenger_id
        self.__passenger_name = passenger_name
        self.__age = age
        self.__gender = gender
        self.__phone_number = phone_number

    @property
    def passenger_id(self):
        return self.__passenger_id

    @property
    def passenger_name(self):
        return self.__passenger_name

    @property
    def age(self):
        return self.__age

    @property
    def gender(self):
        return self.__gender

    @property
    def phone_number(self):
        return self.__phone_number

    def display_passenger_details(self):
        print("Passenger ID:", self.__passenger_id)
        print("Passenger Name:", self.__passenger_name)
        print("Age:", self.__age)
        print("Gender:", self.__gender)
        print("Phone Number:", self.__phone_number)

