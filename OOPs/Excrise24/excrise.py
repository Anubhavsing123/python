# Exercise 24: Vector Addition Using __add__() Overloading

class Vector:
    def __init__(self,x_axis,y_axis):
        self.x=x_axis
        self.y=y_axis
    def __add__(self, other):
        return Vector(self.x+other.x,other.y+self.y)
    def __repr__(self):
        return f"Vector({self.x}, {self.y})"
v1 = Vector(2, 3)
v2 = Vector(4, 1)

result = v1 + v2
print(result)
