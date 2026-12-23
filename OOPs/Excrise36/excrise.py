# Exercise 36: Car Built with Composition

class PetrolEngine:
    def start(self):
        return "Petrol engine roars"


class ElectricEngine:
    def start(self):
        return "Electric motor hums"
class GPS:
    def route(self, destination):
        return f"Route to {destination} calculated"


class Car:
    def __init__(self,model,gps,engine):
        self.model=model
        self.gps=gps
        self.engine=engine

    def start(self):
        return f"{self.model}: {self.engine.start()}"

    def navigate(self, destination):
        return self.gps.route(destination)
car = Car(model="Model X", engine=PetrolEngine(), gps=GPS())
print(car.start())
print(car.navigate("Airport"))

car.engine = ElectricEngine()           # swap a part at runtime
print(car.start())

