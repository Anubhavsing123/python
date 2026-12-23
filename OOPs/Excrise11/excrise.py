# Exercise 11: Coffee Machine with Multi-Resource Tracking
class Coffee:
    def __init__(self,water,coffee,milk):
        self.water=water
        self.coffee=coffee
        self.milk=milk
    def make_latte(self):
        water=200
        coffee=300
        milk=500
        if self.water>=water and self.coffee>=coffee and self.milk>=milk:
            self.water -= water
            self.coffee -= coffee
            self.milk -= milk
            print(f"Latte made! Remaining - Water: {self.water}ml, Coffee: {self.coffee}g, Milk: {self.milk}ml")
        else:
            print("Not enough resources to make a latte.")

p=Coffee(100,300,500)

p.make_latte()