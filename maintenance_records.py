from car import Car
class MaintenanceRecords:
    def __init__(self):
        self.records = []

    def add_records(self, maintance_type, date, milleage, cost: int):
        if not isinstance(maintance_type, str) or not maintance_type:
            raise ValueError("Maintenance type must be a non-empty string.")
        if not isinstance(date, str) or not date:
            raise ValueError("Date must be a non-empty string.")
        if not isinstance(milleage, int) or milleage < 0:
            raise ValueError("Mileage must be a non-negative integer.")
        if not isinstance(cost, (int, float)) or cost < 0:
            raise ValueError("Cost must be a non-negative number.")

        record = {
            "maintenance_type": maintance_type,
            "date": date,
            "mileage": milleage,
            "cost": cost
        }
        self.records.append(record)