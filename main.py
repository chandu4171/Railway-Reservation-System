
from train import Train
from passenger import Passenger
from reservation import Reservation
from railway_system import RailwaySystem
from senior_passenger import SeniorPassenger
from general_passenger import GeneralPassenger
from database import Database


# CREATE TRAIN OBJECTS

train1 = Train(
    12760,
    "Charminar Express",
    "Hyderabad",
    "Vijayawada",
    100,
    450
)

train2 = Train(
    12780,
    "Godavari Express",
    "Hyderabad",
    "Visakhapatnam",
    80,
    600
)


# CONNECT TO MYSQL DATABASE

db = Database()

db.insert_train(train1)
db.insert_train(train2)


# CREATE PASSENGER OBJECTS

passenger1 = Passenger(
    101, "Chandra", 23, "Male", 9876543210
)

passenger2 = Passenger(
    102, "Kumar", 24, "Male", 9876543211
)

senior1 = SeniorPassenger(
    103, "Ravi", 65, "Male", 9876543212
)

general1 = GeneralPassenger(
    104, "Arun", 25, "Male", 9876543213
)
db.insert_passenger(passenger1)
db.insert_passenger(passenger2)
db.insert_passenger(senior1)
db.insert_passenger(general1)


# CREATE RESERVATION OBJECT

reservation1 = Reservation(db)


# RAILWAY SYSTEM

railway = RailwaySystem()

railway.add_train(train1)
railway.add_train(train2)


print("\nAVAILABLE TRAINS")

railway.search_trains("Hyderabad", "Vijayawada")


# TICKET BOOKING

print("\nTICKET BOOKING")

reservation1.book_ticket(train1, passenger1)
reservation1.book_ticket(train1, passenger2)
reservation1.book_ticket(train2, passenger1)


# SEAT AVAILABILITY

print("\nSEAT AVAILABILITY")

reservation1.check_seat_availability(train1)


# FARE CALCULATION

print("\nFARE CALCULATION")

reservation1.calculate_fare(train2, 3)


# SENIOR CITIZEN FARE

print("\nSENIOR CITIZEN FARE")

reservation1.calculate_senior_fare(train2, senior1)


# POLYMORPHISM

print("\nPOLYMORPHISM")

passengers = [senior1, general1]

for passenger in passengers:
    print(
        passenger.passenger_name,
        "Fare:",
        passenger.calculate_fare(train2.ticket_price)
    )

# TICKET CANCELLATION

# TICKET CANCELLATION

print("\nTICKET CANCELLATION")

reservation1.cancel_ticket(Reservation.pnr_counter - 2, train1)

print("\nUPDATED SEAT AVAILABILITY")

reservation1.check_seat_availability(train1)
