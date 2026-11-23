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

# Car Details Dictionary
car_details = {}
for i in range(3):
    print('Please enter your car make:')
    while True:        
        try:
            make = input().strip()
            if not make  and isinstance(make, str):
                print("Invalid input. Please enter a valid car make.")
                continue            
            car_details['make'] = make
            break
        except:
            print("Invalid input. Please enter a valid car make.")
    
    print('Please enter your car model:')
    while True:
        try:
            model = input().strip()
            if not model or len(model) == 0:
                print("Invalid input. Please enter a valid car model.")
                continue
            car_details['model'] = model
            break
        except:
            print("Invalid input. Please enter a valid car model.")
    
    

    print('Please enter your car year:')
    while True:
        try:
            year = input().strip()
            if not year or len(year) == 0 or not year.isdigit() or int(year) < 1886 or int(year) > 2026:
                print("Invalid input. Please enter a valid car year.")
                continue
            car_details['year'] = year
            break
        except:
            print("Invalid input. Please enter a valid car year.")
    

    print('Please enter your car mileage:')
    while True:
        try:
            mileage = input().strip()
            if not mileage or len(mileage) == 0 or not mileage.isdigit():
                print("Invalid input. Please enter a valid car mileage.")
                continue
            car_details['mileage'] = mileage
            break
        except:
            print("Invalid input. Please enter a valid car mileage.")
    print(f"Car details added: {car_details}")
    break



# add a maintenance record function
list_of_maintenance_history = []
def add_maintenance_record():
    """
    This function will allow users to add a maintenance record for their car.
    It will prompt the user to enter the date, type of maintenance, and cost of the maintenance.
    The function will store the record in a dictionary for future reference.
    """
    
    maintenance_record = {}
    print("Please enter the date of the maintenance (MM/DD/YYYY):")
    while True:
        try:
            date = input().strip()
            if not date or len(date) == 0:
                print("Invalid input. Please enter a valid date.")
                continue
            maintenance_record['date'] = date
            break
        except:
            print("Invalid input. Please enter a valid date.")
    
    print("Please enter the type of maintenance:")
    while True:
        try:
            maintenance_type = input().strip()
            if not maintenance_type or len(maintenance_type) == 0:
                print("Invalid input. Please enter a valid type of maintenance.")
                continue
            maintenance_record['type'] = maintenance_type
            break
        except:
            print("Invalid input. Please enter a valid type of maintenance.")
    
    print("Please enter the cost of the maintenance:")
    while True:
        try:
            cost = input().strip()
            if not cost or len(cost) == 0 or not cost.replace('.', '', 1).isdigit():
                print("Invalid input. Please enter a valid cost.")
                continue
            maintenance_record['cost'] = cost
            break
        except:
            print("Invalid input. Please enter a valid cost.")
    
    list_of_maintenance_history.append(maintenance_record)
    return maintenance_record

# view history of maintenance records function
def view_history_of_maintenance_records(list_of_maintenance_history):
    """
    This function will allow users to view the history of maintenance records for their car.
    It will display the date, type of maintenance, and cost of the maintenance for each record.
    """
    print("Maintenance History:")
    for record in list_of_maintenance_history:
        print("----------------------------")
        print(f"{list_of_maintenance_history.index(record) + 1}. Date: {record['date']}")
        print(f"   Type: {record['type']}")
        print(f"   Cost: {record['cost']}")
        print()
        
# This function will calculate the total cost of maintenance records for the car.
def calculate_total_cost(list_of_maintenance_history):
    total_cost = 0
    for record in list_of_maintenance_history:
        total_cost += float(record['cost'])
    return total_cost


# This function will look up maintenance records by date and return the record if found.
def lookup_maintenance_record_by_date(date):
    for record in list_of_maintenance_history:
        if record['date'] == date:
            return record
    return None


# Main menu
while True:
    print("Please select what you want to do:")
    print("1. View car details")
    print("2. Add a maintenance record")
    
    print("3. View maintenance history")
    print("4. Total cost of maintenance records")
    print("5. Lookup maintenance record by date")
    print()


    choice = input()

    if choice == "1":
        print(f"Car details: {car_details}")
    elif choice == "2":
        maintenance_record = add_maintenance_record()

    elif choice == "3":
        view_history_of_maintenance_records(list_of_maintenance_history)
    elif choice == "4":
        total_cost = calculate_total_cost(list_of_maintenance_history)
        print(f"Total cost of maintenance records: ${total_cost:.2f}")
    elif choice == "5":
        print("Please enter the date of the maintenance record you want to lookup:")
        date = input().strip()
        record = lookup_maintenance_record_by_date(date)
        if record:
            print("Maintenance record found:")
            print(f"Date: {record['date']}")
            print(f"Type: {record['type']}")
            print(f"Cost: {record['cost']}")
        else:
            print("Maintenance record not found.")
    else:
        print("Invalid choice. Please select a valid option.")