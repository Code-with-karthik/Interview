class Animal:
    def __init__(self, animal_type=None, environment=None):
        self.animal_type = animal_type
        self.environment = environment

    def desc_type(self):
        print(f"It is a {self.animal_type} animal.")

class Mammal:
    def __init__(self, family=None):
        self.family = family
        self.type = "mammal"

    def desc_mammal(self):
        print(f"This animal is a mammmal and belongs to {self.family} family.")

class Tiger(Animal, Mammal):
    def __init__(self, animal_type, environment, species, colour):
        Animal.__init__(self, animal_type, environment)
        Mammal.__init__(self, species)
        self.colour = colour

    def desc_tiger(self):
        print(f"The animal tiger is a {self.animal_type} lives in {self.environment}. It has {self.colour} colour skin.")

tiger = Tiger("wild", "jungle", "cat", "yelloe")
tiger.desc_tiger()
tiger.desc_mammal()
tiger.desc_type()
