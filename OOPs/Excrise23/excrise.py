# Exercise 23: Type Checking with isinstance() & issubclass()
class Animal:
    pass
class Dog(Animal):
    pass
d = Dog()
print(isinstance(d,Animal))
print(isinstance(d,Dog))
print(issubclass(Dog,Animal))
print(issubclass(Animal,Dog))