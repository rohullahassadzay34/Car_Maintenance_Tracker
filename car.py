"""
Program: Car Maintenance Tracker - Project 2
Author: Rohullah Assadzay
Purpose: Defines the Car class and validates vehicle information.
Starter Resources: Car Maintenance Tracker - Project 1
Date: December 1, 2026
"""

"""Represents a car and stores its basic vehicle information."""


class Car:
    """
    Initialize a car with its make, model, year, mileage, and engine type.
    Raise ValueError if any of the provided information is invalid.
    """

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

    """Return the car's information as a dictionary for JSON storage."""

    def to_dict(self):
        return {
            "make": self.make,
            "model": self.model,
            "year": self.year,
            "mileage": self.mileage,
            "engine_type": self.engine_type,
        }
