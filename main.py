"""
Program: Car Maintenance Tracker - Project 2
Author: Rohullah Assadzay
Purpose: Provides an interactive application for managing car
information, tracking maintenance records, calculating expenses,
and checking maintenance reminders. Data is stored in a JSON
file for future use.
Starter Resources: Car Maintenance Tracker - Project 1
Date: December 1, 2026
"""

from datetime import datetime

from maintenance_records import MaintenanceRecords
from car import Car
from jsonStroage import save_data, load_data

"""
Prompt the user to enter vehicle information and create a Car object.

Repeat the input process if invalid information is provided.
Return the successfully created Car object.
"""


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


"""Display the car's make, model, year, mileage, and engine type."""


def view_car_info(car: Car):
    print("===== CAR INFORMATION =====")
    print(f"Make: {car.make}")
    print(f"Model: {car.model}")
    print(f"Year: {car.year}")
    print(f"Mileage: {car.mileage}")
    print(f"Engine Type: {car.engine_type}")


"""
Prompt the user to update the car's current mileage.

Validate that the new mileage is an integer and is not lower
than the existing mileage.
"""


def update_mileage(car: Car):
    print(f"Current mileage: {car.mileage}")
    while True:
        try:
            new_mileage = int(input("Please enter the new mileage: "))
            if new_mileage < car.mileage:
                print(
                    "New mileage cannot be less than current mileage. Please try again."
                )
            else:
                car.mileage = new_mileage
                print(f"Mileage updated to {car.mileage}.")
                break
        except ValueError:
            print("Invalid input. Please enter a valid integer for mileage.")


"""
Prompt the user for maintenance information and add a new record.

Validate that the maintenance mileage does not exceed the car's
current mileage and handle invalid user input.
"""


def add_maintenance_record(car: Car, maintenance: MaintenanceRecords):
    print("===== ADD MAINTENANCE RECORD =====")
    try:
        maintenance_type = (
            input(
                "Please enter the maintenance type (e.g., Oil change, Tire rotation): "
            )
            .strip()
            .capitalize()
        )
        while True:
            date = input("Please enter the date of maintenance (YYYY-MM-DD): ")

            try:
                date = datetime.strptime(date, "%Y-%m-%d").strftime("%Y-%m-%d")
                break
            except ValueError:
                print("Invalid date. Please use YYYY-MM-DD format.")
            
        mileage = int(input("Please enter the mileage at the time of maintenance: "))
        
        cost = float(input("Please enter the cost of maintenance: "))
        maintenance.add_record(maintenance_type, date, mileage, cost)
        if mileage > car.mileage:
            car.mileage = mileage
            print(f"Current car mileage updated to {car.mileage}.")
        print("Maintenance record added successfully.")
    except ValueError as e:
        print(f"Error: {e}. Please try again.")
    


"""
Display all maintenance records with their record numbers,
maintenance types, dates, mileages, and costs.

Display a message if no maintenance records exist.
"""


def view_maintenance_records(maintenance: MaintenanceRecords):
    records = maintenance.get_records()
    if records:
        print("===== MAINTENANCE HISTORY =====")
        record_num = 1
        for record in records:
            print(f"Record #{record_num}")
            print(f'Maintenance Type: {record["maintenance_type"]}')
            print(f'Date: {record["date"]}')
            print(f'Mileage: {record["mileage"]}')
            print(f'Cost: ${record["cost"]:.2f}')
            record_num += 1
    else:
        print("No maintenance records found.")


"""
Prompt the user for a maintenance type and date, then display
all matching maintenance records.

Handle invalid search information and notify the user if no
matching records are found.
"""


def lookup_maintenance_record(maintenance: MaintenanceRecords):
    try:
        maintenance_type = (
            input("Please enter the maintenance type you would like to look up!")
            .strip()
            .capitalize()
        )
        date = input("Please enter the date in the format of (%Y-%m-%d)")

        looked_up_record = maintenance.search_records(maintenance_type, date)

        if looked_up_record:
            print("Matching records found:")
            for record in looked_up_record:
                print(f'Maintenance Type: {record["maintenance_type"]}')
                print(f'Date: {record["date"]}')
                print(f'Mileage: {record["mileage"]}')
                print(f'Cost: ${record["cost"]:.2f}')
        else:
            print("No matching records found.")
    except ValueError as e:
        print(f"Error: {e}. Please try again.")


"""
Display existing maintenance records and allow the user to
delete a record by its displayed record number.

Handle invalid input and out-of-range record numbers.
"""


def delete_maintenance_record(maintenance: MaintenanceRecords):
    if not maintenance.get_records():
        print("No maintenance records to delete.")
        return
    view_maintenance_records(maintenance)
    try:
        index = int(
            input("Please enter the index of the record you would like to delete: ")
        )
        index -= 1  # Adjust for zero-based index
        deleted_record = maintenance.delete_record(index)
        print(
            f"Deleted record: {deleted_record['maintenance_type']} on {deleted_record['date']} with mileage {deleted_record['mileage']} and cost ${deleted_record['cost']:.2f}"
        )
    except (ValueError, IndexError):
        print("Invalid input. Please enter a valid integer for the index.")


"""Calculate and display the total cost of all maintenance records."""


def calculate_total_cost(maintenance: MaintenanceRecords):
    total_cost = maintenance.calculate_cost()
    print(f"Total maintenance cost: ${total_cost:.2f}")


"""
Check whether an oil change is due and display the result.

Notify the user if no oil change records exist.
"""


def check_oil_change_due(car: Car, maintenance: MaintenanceRecords):
    result = maintenance.is_oil_change_due(car.mileage)
    if result is None:
        print("No oil change records found.")
    elif result:
        print("Oil change is due.")
    else:
        print("Oil change is not due.")


"""
Check whether a tire rotation is due and display the result.

Notify the user if no tire rotation records exist.
"""


def check_tire_rotation_due(
    car: Car,
    maintenance: MaintenanceRecords,
):
    result = maintenance.is_tire_rotation_due(car.mileage)
    if result is None:
        print("No tire rotation records found.")
    elif result:
        print("Tire rotation is due.")
    else:
        print("Tire rotation is not due.")


"""
Check whether tire replacement is due and display the result.

Notify the user if no tire change records exist.
"""


def check_tire_replacement_due(car: Car, maintenance: MaintenanceRecords):
    result = maintenance.is_tire_change_due(car.mileage)
    if result is None:
        print("No tire replacement records found.")
    elif result:
        print("Tire replacement is due.")
    else:
        print("Tire replacement is not due.")


"""Display the available Car Maintenance Tracker menu options."""


def menu():
    print("\n===== CAR MAINTENANCE TRACKER =====")
    print("1. View Car Information")
    print("2. Update Current Mileage")
    print("3. Add Maintenance Record")
    print("4. Save and Exit")
    print("5. View Maintenance Records")
    print("6. Lookup Maintenance Record")
    print("7. Delete Maintenance Record")
    print("8. Calculate Total Maintenance Cost")
    print("9. Check if Oil Change is Due")
    print("10. Check if Tire Rotation is Due")
    print("11. Check if Tire Replacement is Due")


"""
Run the Car Maintenance Tracker application.

Load previously saved data or create a new car if no saved
data exists. Display the interactive menu and execute the
function corresponding to the user's selection.

Save the car information and maintenance records before exiting.
"""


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
        if choice == "1":
            view_car_info(car)
        elif choice == "2":
            update_mileage(car)
        elif choice == "3":
            add_maintenance_record(car, maintenance)
        elif choice == "4":
            save_data(car, maintenance)
            break
        elif choice == "5":
            view_maintenance_records(maintenance)
        elif choice == "6":
            lookup_maintenance_record(maintenance)
        elif choice == "7":
            delete_maintenance_record(maintenance)
        elif choice == "8":
            calculate_total_cost(maintenance)
        elif choice == "9":
            check_oil_change_due(car, maintenance)
        elif choice == "10":
            check_tire_rotation_due(car, maintenance)
        elif choice == "11":
            check_tire_replacement_due(car, maintenance)
        else:
            print("Invalid choice. Please select a valid option (1-11).")


if __name__ == "__main__":
    main()
