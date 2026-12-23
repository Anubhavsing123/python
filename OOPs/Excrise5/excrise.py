#  Write a Python program to create a Product class with three instance attributes: name, price, and quantity. Add a method total_value() that returns the total stock value by multiplying price by quantity.
class Product:
    def __init__(self,name,price,quntity):
        self.n=name
        self.pr=price
        self.qu=quntity
    def total_value(self):
        return self.qu*self.pr

p=Product("hl",10,2)
print(p.total_value())
    