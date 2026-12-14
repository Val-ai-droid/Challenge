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




