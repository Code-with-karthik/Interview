#Inheritance

class Vehicle:
    def __init__(self, no_of_wheels, break_type, color, brand):
        self.no_of_wheels = no_of_wheels
        self.break_type = break_type
        self.color = color
        self.brand = brand

    def display_properties(self):
        print(f"number of wheels: {self.no_of_wheels}\nBreak type: {self.break_type}\ncolor: {self.color}\nbrand: {self.brand}")

vehicle1 = Vehicle(4, "Hydralic", "red", "Maruthi")

vehicle1.display_properties()

class Car(Vehicle):
    def __init__(self, no_of_wheels, break_type, color, brand, type):
        super().__init__(no_of_wheels, break_type, color, brand)
        self.type = type

    def display(self):
        super().display_properties() 
        print(f"Type: {self.type}")

class Sedan(Car):
    def __init__(self, no_of_wheels, break_type, color, brand, no_of_seats):
        super(Car, self).__init__(no_of_wheels, break_type, color, brand)        
        self.no_of_seats = no_of_seats

    def display(self):
        super(Car, self).display_properties()
        print(f"number of seats: {self.no_of_seats}")

car1 = Car(4, "Hydralic", "Blue", "Benz", "sedan")
car1.display()

sedan1 = Sedan(4, "Hydralic", "grey", "Honda", 5)
sedan1.display()
