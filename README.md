
# Railway Reservation System

## Project Overview
The Railway Reservation System is a Python-based console application developed using Object-Oriented Programming (OOP) concepts. It allows users to manage train details, passenger information, ticket bookings, fare calculations, and ticket cancellations.

## Technologies Used
- Python
- MySQL
- MySQL Connector

## OOP Concepts Implemented
1. Classes and Objects
2. Encapsulation
3. Inheritance
4. Polymorphism
5. Abstraction
6. Method Overriding
7. Composition

## Project Features
- Display and search trains
- Store passenger details
- Book railway tickets
- Generate PNR numbers
- Calculate ticket fares
- Provide senior citizen discounts
- Check seat availability
- Cancel tickets
- Store booking information in MySQL

## Project Structure
```text
Railway_Reservation_System/
│
├── main.py
├── train.py
├── passenger.py
├── ticket.py
├── reservation.py
├── railway_system.py
├── senior_passenger.py
├── general_passenger.py
├── fare.py
├── database.py
└── README.md
```

## Database
Database Name: railway_reservation

Tables:
- trains
- passengers
- tickets

## How to Run the Project

1. Install Python.
2. Install MySQL.
3. Install the required connector:

```bash
python -m pip install mysql-connector-python
```

4. Create the database and tables in MySQL.
5. Configure your MySQL credentials in database.py.
6. Run the application:

```bash
python main.py
```

## Author
Chandra Kumar
