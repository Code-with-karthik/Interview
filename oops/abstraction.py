from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def type(self):
        pass
    
    @abstractmethod
    def direction_control(self):
        pass

class Car(Vehicle):
    def type(self):
        return "Car"
    
    def direction_control(self):
        return "Steering Wheel"

car = Car()
print(car.type())  # Output: Car
print(car.direction_control())  # Output: Steering Wheel
