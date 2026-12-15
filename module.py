def describe(student):
    print(f"{student['name']}, {student['grade']} class")

olia = {"name": "Olga", "grade": 9}
taras = {"name": "Taras", "grade": 10}
describe(olia)
describe(taras)

class Cat:
    pass

murka = Cat()
barsik = Cat()
print(type(murka))
print(murka == barsik)

class Cat:
    pass 

murka = Cat()
murka.name = "Murka"
murka.age = 2
print(murka.name, "-", murka.age, "years")

class Book:
    pass

b = Book()
print(type(b))

class Car:
    pass

my_car = Car()
my_car.brand = "Toyota"
my_car.year = 2020
print(my_car.brand, my_car.year)

print(type(3.5))
print(type(True))
print(type(None))
print(type((1, 2)))

class Cat:
    pass

a = Cat()
b = Cat()
c = a
print(a == b)
print(a == c)


class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

b = Book("Лісова пісня", "Леся Українка", 128)
print(f"{b.title} — {b.author}, {b.pages} с.")

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.area = width * height

r = Rectangle(4, 6)
print("Площа:", r.area)















