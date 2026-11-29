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



def load_data():
    try:    
        with open("data.json", "r") as file:
            data = json.load(file)
            car = Car(**data["car"])
            maintenance = MaintenanceRecords()
            for records in data['maintenance_records']:
                maintenance.add_record(records['maintenance_type'], records['date'], records['mileage'], records['cost'])
    except FileNotFoundError:
        return None, MaintenanceRecords()
    except json.JSONDecodeError:
        raise ValueError("Data file is corrupted or not in valid JSON format.")
    return car, maintenance

if __name__ == "__main__":
    car, maintenance = load_data()

    print(car.to_dict())
    print(maintenance.get_records())
    


