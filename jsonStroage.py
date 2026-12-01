"""
Program: Car Maintenance Tracker - Project 2
Author: Rohullah Assadzay
Purpose: Provides persistent storage by saving and loading car
information and maintenance records using a JSON file.
Starter Resources: Car Maintenance Tracker - Project 1
Date: December 1, 2026
"""

import json
from maintenance_records import MaintenanceRecords
from car import Car

"""
Save the car's information and maintenance records to a JSON file.

Convert the car object into a dictionary and store it together
with the maintenance history in data.json.
"""


def save_data(car: Car, maintenance_records: MaintenanceRecords):
    data = {
        "car": car.to_dict(),
        "maintenance_records": maintenance_records.get_records(),
    }
    with open("data.json", "w") as file:
        json.dump(data, file, indent=4)


"""
Load car information and maintenance records from data.json.

Reconstruct and return the Car and MaintenanceRecords objects.
If the file does not exist, return None and an empty
MaintenanceRecords object.

Raise ValueError if the JSON file contains invalid JSON data.
"""


def load_data():
    try:
        with open("data.json", "r") as file:
            data = json.load(file)
            car = Car(**data["car"])
            maintenance = MaintenanceRecords()
            for records in data["maintenance_records"]:
                maintenance.add_record(
                    records["maintenance_type"],
                    records["date"],
                    records["mileage"],
                    records["cost"],
                )
    except FileNotFoundError:
        return None, MaintenanceRecords()
    except json.JSONDecodeError:
        raise ValueError("Data file is corrupted or not in valid JSON format.")
    return car, maintenance
