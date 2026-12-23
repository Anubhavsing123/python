# Exercise 13: Bus Subclass Inheriting from Vehicle

class Velhice:
    def __init__(self,name:str,speed:float):
        self.name=name
        self.speed=speed
    def display(self):
        print(f"{self.name}-{self.speed}")

class Bus(Velhice):
    pass
bus1 = Bus("School Bus", 120)
bus1.display()