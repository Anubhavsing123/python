# Temperature Class with Unit Converters

class Temp:
    def __init__(self,temp):
        self.temp=temp
    def to_fahrenheit(self):
        return (self.temp * 9 / 5) + 32

    def to_kelvin(self):
        return self.temp + 273.15
t = Temp(100)
print("Celsius:", t.temp)
print("Fahrenheit:", t.to_fahrenheit())
print("Kelvin:", t.to_kelvin())
 