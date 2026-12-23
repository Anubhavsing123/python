# Exercise 27: Callable Object Class Using __call__()
class Multiplier:
    def __init__(self,factor):
        self.factor=factor

    def __call__(self, value):
        return self.factor*value

triple = Multiplier(3)
penta = Multiplier(5)

print(triple(10))
print(penta(7))
 
