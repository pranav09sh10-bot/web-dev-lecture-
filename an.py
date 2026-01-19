# Base class
class Vehicle:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def display_info(self):
        print(f"Brand: {self.brand}")
        print(f"Model: {self.model}")


# Derived class from Vehicle
class Car(Vehicle):
    def __init__(self, brand, model, seating_capacity):
        # Call Vehicle constructor
        super().__init__(brand, model)
        self.seating_capacity = seating_capacity

    def display_info(self):
        # Call Vehicle display_info
        super().display_info()
        print(f"Seating Capacity: {self.seating_capacity}")


# Derived class from Car
class ElectricCar(Car):
    def __init__(self, brand, model, seating_capacity, battery_range):
        # Call Car constructor
        super().__init__(brand, model, seating_capacity)
        self.battery_range = battery_range

    def display_info(self):
        # Call Car display_info
        super().display_info()
        print(f"Battery Range: {self.battery_range} km")


# Create an ElectricCar object
tesla = ElectricCar("Tesla", "Model S", 5, 600)

# Display all details
tesla.display_info()