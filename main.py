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


def view_car_info(car: Car):
    print("===== CAR INFORMATION =====")
    print(f"Make: {car.make}")
    print(f"Model: {car.model}")
    print(f"Year: {car.year}")
    print(f"Mileage: {car.mileage}")
    print(f"Engine Type: {car.engine_type}")

def update_mileage(car: Car):
    print(f"Current mileage: {car.mileage}")
    while True:
        try:
            new_mileage = int(input("Please enter the new mileage: "))
            if new_mileage < car.mileage:
                print("New mileage cannot be less than current mileage. Please try again.")
            else:
                car.mileage = new_mileage
                print(f"Mileage updated to {car.mileage}.")
                break
        except ValueError:
            print("Invalid input. Please enter a valid integer for mileage.")
def add_maintenance_record(car: Car, maintenance: MaintenanceRecords):
    print("===== ADD MAINTENANCE RECORD =====")
    maintance_type = input("Please enter the maintenance type (e.g., Oil change, Tire rotation): ")
    date = input("Please enter the date of maintenance (YYYY-MM-DD): ")
    mileage = int(input("Please enter the mileage at the time of maintenance: "))
    cost = float(input("Please enter the cost of maintenance: "))
    try:
        maintenance.add_record(maintance_type, date, mileage, cost)
        print("Maintenance record added successfully.")
    except ValueError as e:
        print(f"Error: {e}. Please try again.")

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
        if choice == '1':
            view_car_info(car)
        elif choice == '2':
            update_mileage(car)
        elif choice == '3':
            add_maintenance_record(car, maintenance)
        elif choice == '11':
            save_data(car, maintenance)
            break
        else:
            print('Feature not implemented yet')


