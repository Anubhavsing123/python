# Write a Python program to create a Vehicle class with two instance attributes: max_speed and mileage. Create an object of the class and print both attributes.

class Vechicle:
    def __init__(self,max_spedd,mileage):
        self.max_speed=max_spedd
        self.mil=mileage
p=Vechicle(30,20)
print(p.max_speed)