"""
Program: Car Maintenance Tracker - Project 2
Author: Rohullah Assadzay
Purpose: Manages maintenance records, calculates maintenance costs,
searches and deletes records, and determines when maintenance is due.
Starter Resources: Car Maintenance Tracker - Project 1
Date: December 1, 2026
"""

from car import Car
from datetime import datetime


class MaintenanceRecords:
    """
    Manage a car's maintenance history and determine when maintenance
    services are due.
    """

    """Initialize an empty list to store maintenance records."""

    def __init__(self):

        self.records = []

    """
    Validate and add a maintenance record containing the maintenance
    type, date, mileage, and cost.

    Raise ValueError if any of the provided information is invalid.
    """

    def add_record(
        self, maintance_type: str, date: str, milleage: int, cost: int | float
    ):

        if not isinstance(maintance_type, str) or not maintance_type:
            raise ValueError("Maintenance type must be a non-empty string.")

        if isinstance(date, str):
            try:
                datetime.strptime(date, "%Y-%m-%d")
            except ValueError as e:
                raise ValueError("Date must be valid and follow YYYY-MM-DD format.")
        else:
            raise ValueError

        if not isinstance(milleage, int) or milleage < 0:
            raise ValueError("Mileage must be a non-negative integer.")

        if not isinstance(cost, (int, float)) or cost < 0:
            raise ValueError("Cost must be a non-negative number.")

        record = {
            "maintenance_type": maintance_type,
            "date": date,
            "mileage": milleage,
            "cost": cost,
        }
        self.records.append(record)

    """Calculate and return the total cost of all maintenance records."""

    def calculate_cost(self):
        total_cost = 0
        for record in self.records:
            total_cost += record["cost"]
        return total_cost

    """
    Search maintenance records by maintenance type and date.

    Return a list of matching records or an empty list if no matches
    are found. Raise ValueError if the search information is invalid.
    """

    def search_records(self, maintenance_type: str, date: str):

        if not isinstance(maintenance_type, str) or not maintenance_type:
            raise ValueError("Maintenance type must be a non-empty string.")

        if isinstance(date, str):
            try:
                datetime.strptime(date, "%Y-%m-%d")
            except ValueError as e:
                raise ValueError("Date must be valid and follow YYYY-MM-DD format.")
        else:
            raise ValueError

        matched_records = []
        for record in self.records:
            if (
                record["date"] == date
                and record["maintenance_type"] == maintenance_type
            ):
                matched_records.append(record)

        return matched_records

    """Return the list of all maintenance records."""

    def get_records(self):
        return self.records

    """
    Remove and return a maintenance record at the specified index.

    Raise ValueError if the index is invalid or IndexError if the
    index is out of range.
    """

    def delete_record(self, index: int):
        if not isinstance(index, int) or index < 0:
            raise ValueError("Index must be a non-negative integer.")
        try:
            return self.records.pop(index)
        except IndexError:
            raise IndexError(
                "Index out of range. No record exists at the provided index."
            )

    """
Return the most recent maintenance record of the specified type.

Return None if no matching maintenance record exists.
Raise ValueError if the maintenance type is invalid.
"""

    def get_latest_record(self, maintenance_type: str):
        if not isinstance(maintenance_type, str) or not maintenance_type:
            raise ValueError("Maintenance type must be a non-empty string.")

        latest_record = None
        for record in self.records:
            if record["maintenance_type"] == maintenance_type:
                if latest_record is None or record["date"] > latest_record["date"]:
                    latest_record = record

        return latest_record

    """
Determine whether an oil change is due based on mileage and date.

An oil change is considered due after 3000 miles or 90 days.

Return True if due, False if not due, or None if no oil change
record exists. Raise ValueError if a record exists and the
current mileage is invalid.
"""

    def is_oil_change_due(self, current_mileage: int):
        latest_record = self.get_latest_record("Oil change")

        if latest_record:
            today = datetime.now().date()
            service_date = datetime.strptime(latest_record["date"], "%Y-%m-%d").date()
            days_passed = (today - service_date).days
            if (
                isinstance(current_mileage, int)
                and current_mileage >= latest_record["mileage"]
            ):
                return (current_mileage - latest_record["mileage"]) >= 3000 or (
                    days_passed >= 90
                )
            else:
                raise ValueError(
                    "Current mileage must be an integer and cannot be lower than the last service mileage."
                )
        else:
            return None

    """
Determine whether a tire rotation is due based on mileage.

A tire rotation is considered due after 5000 miles.

Return True if due, False if not due, or None if no tire rotation
record exists. Raise ValueError if a record exists and the
current mileage is invalid.
"""

    def is_tire_rotation_due(self, current_mileage: int):
        latest_record = self.get_latest_record("Tire rotation")

        if latest_record:
            if (
                isinstance(current_mileage, int)
                and current_mileage >= latest_record["mileage"]
            ):
                return (current_mileage - latest_record["mileage"]) >= 5000
            else:
                raise ValueError(
                    "Current mileage must be an integer and cannot be lower than the last service mileage."
                )
        else:
            return None

    """
Determine whether tire replacement is due based on mileage.

Tire replacement is considered due after 25000 miles.

Return True if due, False if not due, or None if no tire change
record exists. Raise ValueError if a record exists and the
current mileage is invalid.
"""

    def is_tire_change_due(self, current_mileage: int):
        latest_record = self.get_latest_record("Tire change")

        if latest_record:
            if (
                isinstance(current_mileage, int)
                and current_mileage >= latest_record["mileage"]
            ):
                return (current_mileage - latest_record["mileage"]) >= 25000
            else:
                raise ValueError(
                    "Current mileage must be an integer and cannot be lower than the last service mileage."
                )
        else:
            return None
