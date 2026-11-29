"""
Car Maintainance Tracker
Rohullah Assadzay
This program will help users to track their car maintenance records. It will allow users to add, view, and lookup maintenance records for their cars. The program will store the records in a dictionary for future reference.
9/22/2026
"""
print("Welcome to the Car Maintenance Tracker!")
print("This program will help track your car maintenance records.")
print("You can add, view, and lookup maintenance records for your cars.")

print("Please enter the make, model, year and mileage of your car to start tracking its maintenance records.")

from maintenance_records import MaintenanceRecords
from car import Car
from jsonStroage import save_data, load_data


def create_car():
    while True:
        try:
            make = input("Please, enter the make of your car!")
            model = input("Please, enter the model of your car!")
            year = int(input("Please, enter the year of your car!"))
            mileage = int(input("Please, enter the mileage of your car!"))
            engine_type = input("Please, enter the type of your engine!")
            car = Car(make, model, year, mileage, engine_type)
            return car
        except ValueError as e:
            print(f"Error: {e}. Please try again.")




