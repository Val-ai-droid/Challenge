class Person:
    def __init__(self, name):
        self.name = name

    def greet(self):
        print(f"Привіт, я {self.name}")

class Student(Person):
    def study(self, subject):
        print(f"{self.name} вчить {subject}")

olia = Student("Оля")
olia.greet()
olia.study("математику")
