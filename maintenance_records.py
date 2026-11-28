from car import Car
from datetime import datetime
class MaintenanceRecords:
    def __init__(self):
        self.records = []

    def add_record(self, maintance_type: str, date: str, milleage: int, cost: int | float):

        if not isinstance(maintance_type, str) or not maintance_type:
            raise ValueError("Maintenance type must be a non-empty string.")
        
        if  isinstance(date, str):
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
            "cost": cost
        }
        self.records.append(record)


    def calculate_cost(self):
        total_cost = 0
        for record in self.records:
            total_cost += record['cost']
        return total_cost
    

    def search_records(self, maintenance_type: str, date: str):

        if not isinstance(maintenance_type, str) or not maintenance_type:
            raise ValueError("Maintenance type must be a non-empty string.")

        if  isinstance(date, str):
            try:
                datetime.strptime(date, "%Y-%m-%d")
            except ValueError as e:                
                raise ValueError("Date must be valid and follow YYYY-MM-DD format.")
        else: 
            raise ValueError
        
        matched_records = []
        for record in self.records:    
            if record['date'] == date and record['maintenance_type'] == maintenance_type:               
                matched_records.append(record)

        return matched_records
    

    def get_records(self):
        return self.records


    def delete_record(self, index: int):
        if not isinstance(index, int) or index < 0:
            raise ValueError ("Index must be a non-negative integer.")
        try:
            return self.records.pop(index)
        except IndexError:
            raise IndexError ("Index out of range. No record exists at the provided index.") 
        

    def get_latest_record(self, maintenance_type: str):
        if not isinstance(maintenance_type, str) or not maintenance_type:
            raise ValueError("Maintenance type must be a non-empty string.")

        latest_record = None
        for record in self.records:
            if record['maintenance_type'] == maintenance_type:
                if latest_record is None or record['date'] > latest_record['date']:
                    latest_record = record

        return latest_record


    def is_oil_change_due(self, current_mileage: int):
        latest_record = self.get_latest_record("Oil change")       
        
        if latest_record:  
            today = datetime.now().date()
            service_date = datetime.strptime(latest_record['date'], "%Y-%m-%d").date()
            days_passed = (today - service_date).days           
            if isinstance(current_mileage, int) and current_mileage >= latest_record['mileage']: 
               return (current_mileage - latest_record['mileage']) >= 3000 or (days_passed >= 90)                  
            else:
                raise ValueError ("Current mileage must be an integer and cannot be lower than the last service mileage.")
        else:
            return None


    def is_tire_rotation_due(self, current_mileage: int):
        latest_record = self.get_latest_record("Tire rotation")       
        
        if latest_record:                  
            if isinstance(current_mileage, int) and current_mileage >= latest_record['mileage']: 
               return (current_mileage - latest_record['mileage']) >= 5000                  
            else:
                raise ValueError ("Current mileage must be an integer and cannot be lower than the last service mileage.")
        else:
            return None


    def is_tire_change_due(self, current_mileage: int):
        latest_record = self.get_latest_record("Tire change")       
        
        if latest_record:                  
            if isinstance(current_mileage, int) and current_mileage >= latest_record['mileage']: 
               return (current_mileage - latest_record['mileage']) >= 25000                  
            else:
                raise ValueError ("Current mileage must be an integer and cannot be lower than the last service mileage.")
        else:
            return None
        

        

