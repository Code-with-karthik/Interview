from abc import ABC, abstractmethod

"""
class Polygon(ABC):

    @abstractmethod
    def noofsides(self):
        pass
    
    @abstractmethod
    def name(self):
        pass

class Triangle(Polygon):

    # overriding abstract method
    def noofsides(self):
        print("I have 3 sides")

    def name(self):
        return self.name

# Driver code
R = Triangle()
R.name = "Trinagle"
R.noofsides()
print(R.name)

"""

class Animal:
    def printSize(self):
        print('very')

class mammal:
    def printSize(self):
        print('milk')

class Hamster(mammal, Animal):
    def printSize(self):
        super().printSize()
        print('small')

h = Hamster()
h.printSize()