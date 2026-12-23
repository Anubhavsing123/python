# Exercise 12: Shared Class Attribute Across Instances

class Velhice:
    color:str="White"
    def __init__(self,name:str,speed:float):
        self.name=name
        self.speed=speed
v1=Velhice("Tesla",100)
v2=Velhice("BMW",200)
print(f"{v1.name} - Color: {v1.color}, Speed: {v1.speed}")
print(f"{v2.name} - Color: {v2.color}, Speed: {v2.speed}")
Velhice.color="RED"

print(f"{v1.name} - Color: {v1.color}, Speed: {v1.speed}")
print(f"{v2.name} - Color: {v2.color}, Speed: {v2.speed}")