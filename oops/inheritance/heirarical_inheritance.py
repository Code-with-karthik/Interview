class Animal:
    def __init__(self, animal_type=None):
        self.animal_type = animal_type

    def desc_type(self):
        print(f"It is a {self.animal_type} animal.")

class Tiger(Animal):
    def __init__(self, animal_type, color):
        super().__init__(animal_type)
        self.color = color

class Dog(Animal):
    def __init__(self, animal_type, name):
        super().__init__(animal_type)
        self.name = name

    def desc_type(self):
        super().desc_type()
        print(f"The {self.animal_type} animals are generally safe to human contact. This paritcular dogs's name is {self.name}")

dog = Dog("pet", "buddy")
dog.desc_type()
tiger = Tiger("Wild", "Jungle")
tiger.desc_type()