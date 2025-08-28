# Base class
class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def start(self):
        print(f"{self.brand} {self.model} ({self.year}) is starting...")

    def drive(self):
        print(f"{self.brand} {self.model} is now driving on the road.")

    def info(self):
        return f"{self.year} {self.brand} {self.model}"


# Derived class (SUV) inheriting from Car
class SUV(Car):
    def __init__(self, brand, model, year, seats, fuel_capacity):
        # Call parent constructor
        super().__init__(brand, model, year)
        self.seats = seats
        self._fuel = fuel_capacity   # Encapsulation: _fuel is "protected"
        self.fuel_capacity = fuel_capacity

    def drive(self):
        # Polymorphism: override the Car drive method
        if self._fuel > 0:
            print(
                f"{self.brand} {self.model} is cruising off-road with {self.seats} seats!")
            self._fuel -= 10
        else:
            print(f"{self.brand} {self.model} has no fuel. Please refuel!")

    def refuel(self, liters):
        if self._fuel + liters <= self.fuel_capacity:
            self._fuel += liters
            print(f"Refueled {liters} liters. Current fuel: {self._fuel}L")
        else:
            self._fuel = self.fuel_capacity
            print(f"Tank is full at {self.fuel_capacity}L!")

    def info(self):
        # Extend parent method with more details
        return f"{super().info()} | Seats: {self.seats} | Fuel: {self._fuel}/{self.fuel_capacity}L"


# --- Example usage ---
if __name__ == "__main__":
    # Create SUV objects with unique values
    suv1 = SUV("Toyota", "Land Cruiser", 2022, 7, 80)
    suv2 = SUV("Range Rover", "Sport", 2023, 5, 70)

    suv1.start()
    print(suv1.info())
    suv1.drive()
    suv1.refuel(20)
    print(suv1.info())

    print("\n--- Another SUV ---")
    suv2.start()
    print(suv2.info())
    suv2.drive()
    suv2.drive()  # fuel decreases
    suv2.refuel(50)
    print(suv2.info())
