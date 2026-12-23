# Exercise 25: Cart Length Using __len__() Overloading
class Cart:
    def __init__(self):
        self.item=[]
    def add_item(self, item):
        self.item.append(item)
        
    def __len__(self):
        return len(self.item)


cart = Cart()
cart.add_item("apple")
cart.add_item("banana")
cart.add_item("mango")

print("Number of items in cart:", len(cart))