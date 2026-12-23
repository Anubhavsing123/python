# Write a Python program to create a Student class that stores a student’s name and a list of marks. Add a method average() that calculates and returns the average of all marks.
class Student:
    def __init__(self,name,mark):
        self.marks=mark
        self.name=name
    def  avg(self)->list:
        return sum(self.marks) / len(self.marks)
s1 = Student("Alice", [85, 90, 78, 92, 88])
print(f"{s1.name}'s Average Grade: {s1.avg()}")