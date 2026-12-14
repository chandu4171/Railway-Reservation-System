
from train import Train
from passenger import Passenger
from reservation import Reservation
from railway_system import RailwaySystem
from senior_passenger import SeniorPassenger
from general_passenger import GeneralPassenger
from database import Database


# 1. CREATE TRAIN OBJECTS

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

train3 = Train(
    12615,
    "Chennai Express",
    "Hyderabad",
    "Chennai",
    120,
    550
)


# 2. CONNECT TO MYSQL DATABASE

db = Database()

db.insert_train(train1)
db.insert_train(train2)
db.insert_train(train3)


# 3. CREATE RESERVATION OBJECT

reservation1 = Reservation(db)


# 4. RAILWAY SYSTEM

railway = RailwaySystem()

railway.add_train(train1)
railway.add_train(train2)
railway.add_train(train3)


# 5. TRAIN SEARCH

print("\n========== TRAIN SEARCH ==========")

source = input("Enter source station: ")
destination = input("Enter destination station: ")

railway.search_trains(source, destination)


# 6. TICKET BOOKING

print("\n========== TICKET BOOKING ==========")

count = int(input("\nHow many tickets do you want to book? "))

for i in range(count):

    print(f"\n--- PASSENGER {i+1} DETAILS ---")

    name = input("Enter passenger name: ")
    age = int(input("Enter age: "))
    gender = input("Enter gender: ")
    phone = int(input("Enter phone number: "))

    # SELECT TICKET TYPE

    print("\nSELECT TICKET TYPE")
    print("1. General Ticket")
    print("2. Senior Citizen Ticket")

    choice = int(input("Enter your choice: "))

    if choice == 1:

        passenger = GeneralPassenger(
            200 + i,
            name,
            age,
            gender,
            phone
        )

    elif choice == 2:

        if age >= 60:

            passenger = SeniorPassenger(
                200 + i,
                name,
                age,
                gender,
                phone
            )

        else:
            print("Senior Citizen Ticket is available only for age 60 or above.")
            print("Booking General Ticket instead.")

            passenger = GeneralPassenger(
                200 + i,
                name,
                age,
                gender,
                phone
            )

    else:
        print("Invalid choice. Booking General Ticket.")

        passenger = GeneralPassenger(
            200 + i,
            name,
            age,
            gender,
            phone
        )

    # SAVE PASSENGER DETAILS

    db.insert_passenger(passenger)

    # DISPLAY FARE

    fare = passenger.calculate_fare(train1.ticket_price)

    print("\n========== FARE DETAILS ==========")
    print("Passenger Name:", name)
    print("Ticket Price:", train1.ticket_price)
    print("Final Fare:", fare)

    # BOOK TICKET

    reservation1.book_ticket(train1, passenger)


# 7. SEAT AVAILABILITY

print("\n========== SEAT AVAILABILITY ==========")

reservation1.check_seat_availability(train1)

print("\n========== THANK YOU ==========")
print("Thank you for using Railway Reservation System!")

