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


def menu():
    print("\n===== CAR MAINTENANCE TRACKER =====")
    print("1. View Car Information")
    print("2. Update Current Mileage")
    print("3. Add Maintenance Record")
    print("4. View Maintenance Records")
    print("5. Lookup Maintenance Record")
    print("6. Delete Maintenance Record")
    print("7. Calculate Total Maintenance Cost")
    print("8. Check if Oil Change is Due")
    print("9. Check if Tire Rotation is Due")
    print("10. Check if Tire Replacement is Due")
    print("11. Save and Exit")


def main():
    car, maintenance = load_data()
    if car is None:
        car = create_car()
        save_data(car, maintenance)
    else:
        print(f"Your Car {car.make} {car.model} info has been loaded")

    while True:
        menu()
        choice = input("Please select an option (1-11): ")
        if choice == 11:
            save_data(car, maintenance)
            break
        else:
            print('Feature not implemented yet')


