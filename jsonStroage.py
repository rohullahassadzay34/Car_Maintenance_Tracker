import json
from maintenance_records import MaintenanceRecords
from car import Car

def save_data(car: Car, maintenance_records: MaintenanceRecords):
    data = {
        'car': car.to_dict(),
        'maintenance_records': maintenance_records.get_records()
    }
    with open("data.json", "w") as file:
        json.dump(data, file, indent=4)

if __name__ == "__main__":
    car = Car("Toyota", "Camry", 2017, 125000, "2.5L")

    maintenance = MaintenanceRecords()
    maintenance.add_record("Oil change", "2026-11-20", 120000, 50)

    save_data(car, maintenance)
