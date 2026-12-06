class Animal:
    def __init__(self, animal_type=None, environment=None):
        self.animal_type = animal_type
        self.environment = environment

    def name(self, name=None):
        print(f"Name of the animal is {name}")
    
class Tiger(Animal):
    def __init__(self, animal_type, environment, colour):
        #super().__init__(animal_type, environment)
        self.colour = colour

    def desc_tiger(self):
        print(f"The animal tiger is a {self.animal_type} lives in {self.environment}. It has {self.colour} colour skin.")

tiger = Tiger("mammal", "jungle", "yellow")
tiger.name("tiger")
tiger.desc_tiger()
