class Vehicle:
    def __init__(self, vehicle_type):
        self.type = vehicle_type
    
    def desc_vehicle(self):
        print(f"This vehicle belongs to {self.type} category")

class Tyres(Vehicle):
    def __init__(self, vehicle_type, brand):
        super().__init__(vehicle_type)
        self.brand = brand

    def display_brand(self):
        print(f"The brand of the tyre {self.brand}")

class Car(Tyres):
    def __init__(self, vehicle_type, tyre_brand, brand):
        super().__init__(vehicle_type, tyre_brand)
        self.brand = brand

    def display_car_brand(self):
        print(f"The brand of the car {self.brand}")

car = Car("Passenger", "CEAT", "Hyundai")
car.display_car_brand()
car.display_brand()