#  Write a Python program to create a Rectangle class with length and width as instance attributes, and two methods: area() that returns the area and perimeter() that returns the perimeter.


class Rect:
    def __init__(self,length,width):
        self.a=length
        self.b=width
    def area(self):
        return self.a*self.b
    def pri(self):
        return 2*(self.a+self.b)
p=Rect(3,4)
print(p.area())
print(p.pri())