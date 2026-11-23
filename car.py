class Car:
    def __init__(self, make: str, model: str, year: int, mileage: int, engine_type):
        if not isinstance(make, str) or not make:
            raise ValueError("Make must be a non-empty string.")
        self.make = make

        if not isinstance(model, str) or not model:
            raise ValueError("Model must be a non-empty string.")
        self.model = model
        
        if not isinstance(year, int):
            raise ValueError("Year must be an integer.")
        self.year = year

        if not isinstance(mileage, int):
            raise ValueError("Mileage must be an integer.")
        self.mileage = mileage

        if not isinstance(engine_type, str) or not engine_type:
            raise ValueError("Engine type must be a non-empty string.")
        self.engine_type = engine_type
