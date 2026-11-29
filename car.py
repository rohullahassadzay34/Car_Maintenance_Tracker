class Car:
    def __init__(self, make: str, model: str, year: int, mileage: int, engine_type):
        if not isinstance(make, str) or not make:
            raise ValueError("Make must be a non-empty string.")
        self.make = make

        if not isinstance(model, str) or not model:
            raise ValueError("Model must be a non-empty string.")
        self.model = model
        
        if not isinstance(year, int) or (year < 1985 or year > 2027):
            raise ValueError("Year must be an integer and between 1985 and 2027.")
        self.year = year

        if not isinstance(mileage, int) or mileage < 0:
            raise ValueError("Mileage must be a non-negative integer.")
        self.mileage = mileage

        if not isinstance(engine_type, str) or not engine_type:
            raise ValueError("Engine type must be a non-empty string.")
        self.engine_type = engine_type

    def to_dict(self):
        return {
            "make": self.make,
            "model": self.model,
            "year": self.year,
            "mileage": self.mileage,
            "engine_type": self.engine_type
        }