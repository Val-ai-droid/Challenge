class Student:
    def __init__(self, name):
        self.name = name
        self.grades = []

s = Student("Оля")
s.grades.append(10)
s.grades.append(12)
print(s.name, s.grades)

class Cup:
    def __init__(self, volume):
        self.volume = volume

c = Cup(250)
print(c.volume)

