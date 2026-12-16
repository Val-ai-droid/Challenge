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

class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius
        self.fahrenheit = celsius * 9 / 5 + 32

t = Temperature(25)
print(t.celsius, t.fahrenheit)

class Cat:
    def __init__(self, name):
        self.name = name

    def meow(self):
        print(f"{self.name}: Мяу!")

Cat("Мурка").meow()


import math

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return round(math.pi * self.radius ** 2, 2)

    def length(self):
        return round(2 * math.pi * self.radius, 2)

c = Circle(3)
print(c.area(), c.length())

class Student:
    def __init__(self, name, grades):
        self.name = name
        self.grades = grades

    def average(self):
        return sum(self.grades) / len(self.grades)

s = Student("Оля", [10, 8, 12])
print(f"{s.name}: {s.average()}")
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def describe(self):
        print(f"{self.width}x{self.height}: площа {self.area()}, периметр {self.perimeter()}")

Rectangle(3, 7).describe()

class Greeter:
    def __init__(self, name):
        self.name = name

    def greet(self, hour):
        if hour < 12:
            word = "Доброго ранку"
        elif hour < 18:
            word = "Доброго дня"
        else:
            word = "Доброго вечора"
        print(f"{word}, {self.name}!")

g = Greeter("Оля")
g.greet(9)
g.greet(14)
g.greet(20)

class Lamp:
    def __init__(self):
        self.is_on = False

    def turn_on(self):
        self.is_on = True

    def turn_off(self):
        self.is_on = False

    def status(self):
        if self.is_on:
            print("Лампа увімкнена")
        else:
            print("Лампа вимкнена")

lamp = Lamp()
lamp.status()
lamp.turn_on()
lamp.status()
lamp.turn_off()
lamp.status()

class Wallet:
    def __init__(self, money=0):
        self.money = money

    def add(self, amount):
        self.money += amount

    def spend(self, amount):
        if amount > self.money:
            print("Не вистачає грошей")
        else:
            self.money -= amount

w = Wallet(100)
w.add(50)
w.spend(200)
w.spend(120)
print("Залишок:", w.money)

class Car:
    def __init__(self, brand):
        self.brand = brand
        self.km = 0

    def drive(self, distance):
        self.km += distance

a = Car("Skoda")
b = Car("Toyota")
a.drive(120)
a.drive(30)
b.drive(500)
print(a.brand, a.km)
print(b.brand, b.km)

class Playlist:
    def __init__(self):
        self.songs = []

    def add(self, song):
        self.songs.append(song)

    def count(self):
        return len(self.songs)

    def show(self):
        for i, song in enumerate(self.songs, start=1):
            print(f"{i}. {song}")

pl = Playlist()
pl.add("Обійми")
pl.add("Стефанія")
pl.add("Червона рута")
print("Пісень:", pl.count())
pl.show()

class Student:
    def __init__(self, name, grades):
        self.name = name
        self.grades = grades

    def average(self):
        return sum(self.grades) / len(self.grades)

students = [
    Student("Оля", [10, 9, 11]),
    Student("Тарас", [7, 8, 9]),
    Student("Ніна", [12, 11]),
]
best = max(students, key=lambda s: s.average())
print(f"Найкращий: {best.name} ({best.average()})")

class Pizza:
    currency = "грн"

    def __init__(self, name, price):
        self.name = name
        self.price = price

    def show(self):
        print(f"{self.name}: {self.price} {self.currency}")

Pizza("Маргарита", 180).show()
Pizza("Пепероні", 230).show()

class Dog:
    count = 0

    def __init__(self, name):
        self.name = name
        Dog.count += 1

Dog("Рекс")
Dog("Бім")
Dog("Сірко")
print("Собак:", Dog.count)

class Product:
    vat = 20

    def __init__(self, name, price):
        self.name = name
        self.price = price

    def price_with_vat(self):
        return self.price * (100 + Product.vat) / 100

print(Product("Ручка", 100).price_with_vat())

class Bus:
    wheels = 6

a = Bus()
b = Bus()
a.wheels = 8
Bus.wheels = 4
print(a.wheels, b.wheels)

class Basket:
    def __init__(self):
        self.items = []

    def add(self, item):
        self.items.append(item)

a = Basket()
b = Basket()
a.add("хліб")
b.add("сир")
print(a.items)
print(b.items)

class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __str__(self):
        return f"{self.name} ({self.age} р.)"

rex = Dog("Рекс", 3)
print(rex)

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name} — {self.price:.2f} грн"

print(Product("Молоко", 42.5))

class Clock:
    def __init__(self, hours, minutes):
        self.hours = hours
        self.minutes = minutes

    def __str__(self):
        return f"{self.hours:02d}:{self.minutes:02d}"

print(Clock(9, 5))
print(Clock(18, 30))

class Student:
    def __init__(self, name, grades):
        self.name = name
        self.grades = grades

    def average(self):
        return sum(self.grades) / len(self.grades)

    def __str__(self):
        return f"{self.name}: {len(self.grades)} оцінки, середній бал {self.average():.2f}"

print(Student("Оля", [10, 9, 12]))

class Ticket:
    def __init__(self, film, row):
        self.film = film
        self.row = row

    def __str__(self):
        return f"Квиток на «{self.film}», ряд {self.row}"

print(Ticket("Мавка", 5))

class Engine:
    def __init__(self, power):
        self.power = power

class Car:
    def __init__(self, brand, engine):
        self.brand = brand
        self.engine = engine

engine = Engine(150)
car = Car("Toyota", engine)
print(f"{car.brand}: {car.engine.power} к.с.")

class Book:
    def __init__(self, title):
        self.title = title
class Shelf:
    def __init__(self):
        self.books = []

    def add(self, book):
        self.books.append(book)

    def count(self):
        return len(self.books)

    def show(self):
        for book in self.books:
            print("-", book.title)

shelf = Shelf()
shelf.add(Book("Кобзар"))
shelf.add(Book("Тигролови"))
shelf.add(Book("Енеїда"))
print("На полиці:", shelf.count())
shelf.show()

class Item:
    def __init__(self, name, price, qty):
        self.name = name
        self.price = price
        self.qty = qty

class Order:
    def __init__(self):
        self.items = []

    def add(self, item):
        self.items.append(item)

    def total(self):
        s = 0
        for it in self.items:
            s += it.price * it.qty
        return s

order = Order()
order.add(Item("Піца", 180, 2))
order.add(Item("Сік", 45, 3))
print("До сплати:", order.total(), "грн")

class Student:
    def __init__(self, name, score):
        self.name = name
        self.score = score

class Group:
    def __init__(self, title):
        self.title = title
        self.students = []

    def add(self, student):
        self.students.append(student)

    def average(self):
        s = 0
        for st in self.students:
            s += st.score
        return s / len(self.students)

    def best(self):
        return max(self.students, key=lambda st: st.score)

g = Group("10-Б")
g.add(Student("Оля", 9))
g.add(Student("Тарас", 8))
g.add(Student("Ніна", 11.5))
print(f"{g.title}: середній {g.average()}, найкращий {g.best().name}")

class Song:
    def __init__(self, title, seconds):
        self.title = title
        self.seconds = seconds

class Playlist:
    def __init__(self):
        self.songs = []

    def add(self, song):
        self.songs.append(song)

    def duration(self):
        total = 0
        for song in self.songs:
            total += song.seconds
        return f"{total // 60}:{total % 60:02d}"

pl = Playlist()
pl.add(Song("Обійми", 200))
pl.add(Song("Стефанія", 185))
pl.add(Song("Шум", 241))
print("Тривалість:", pl.duration())

class Square:
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side ** 2

    def perimeter(self):
        return 4 * self.side

sq = Square(5)
print(sq.area(), sq.perimeter())

class PiggyBank:
    def __init__(self):
        self.total = 0

    def put(self, coins):
        self.total += coins

bank = PiggyBank()
bank.put(10)
bank.put(25)
bank.put(5)
print(f"У скарбничці {bank.total} грн")

class Movie:
    def __init__(self, title, year):
        self.title = title
        self.year = year

    def __str__(self):
        return f"{self.title} ({self.year})"

print(Movie("Мавка. Лісова пісня", 2023))

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Сума має бути додатною")
        if amount > self.balance:
            raise ValueError(f"Недостатньо коштів: є {self.balance} грн")
        self.balance -= amount

acc = BankAccount("Оля", 300)
for amount in [100, -5, 500, 150]:
    try:
        acc.withdraw(amount)
        print(f"Знято {amount} грн, залишок {acc.balance} грн")
    except ValueError as e:
        print("Помилка:", e)

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Сума має бути додатною")
        if amount > self.balance:
            raise ValueError(f"Недостатньо коштів: є {self.balance} грн")
        self.balance -= amount

acc = BankAccount("Оля", 300)
for amount in [100, -5, 500, 150]:
    try:
        acc.withdraw(amount)
        print(f"Знято {amount} грн, залишок {acc.balance} грн")
    except ValueError as e:
        print("Помилка:", e)

class Stopwatch:
    def __init__(self):
        self.seconds = 0

    def add(self, seconds):
        self.seconds += seconds

    def __str__(self):
        return f"{self.seconds // 60:02d}:{self.seconds % 60:02d}"

w = Stopwatch()
w.add(45)
w.add(80)
print(w)

class Warehouse:
    def __init__(self):
        self.items = {}

    def add(self, name, qty):
        self.items[name] = self.items.get(name, 0) + qty

    def take(self, name, qty):
        have = self.items.get(name, 0)
        if qty > have:
            print(f"Не вистачає: {name} (є {have})")
        else:
            self.items[name] = have - qty

    def report(self):
        for name, qty in self.items.items():
            print(f"{name}: {qty}")

w = Warehouse()
w.add("цвяхи", 100)
w.add("фарба", 12)
w.take("цвяхи", 50)
w.take("цвяхи", 70)
w.add("фарба", 3)
w.report()

class Student:
    def __init__(self, name):
        self.name = name
        self.grades = []

    def add_grade(self, grade):
        if 1 <= grade <= 12:
            self.grades.append(grade)
        else:
            print(f"Оцінка {grade} неможлива (шкала 1–12)")

    def average(self):
        if not self.grades:
            return 0
        return round(sum(self.grades) / len(self.grades), 1)

    def __str__(self):
        return f"{self.name}, оцінок: {len(self.grades)}, середній бал: {self.average()}"

s = Student("Тарас")
for g in [10, 15, 7, 0, 12]:
    s.add_grade(g)
print(s)

class Car:
    def __init__(self, brand, fuel):
        self.brand = brand
        self.fuel = fuel

    def drive(self, km):
        need = km * 7 / 100
        if need > self.fuel:
            print(f"{self.brand}: не вистачить пального на {km} км")
        else:
            self.fuel -= need
            print(f"{self.brand}: проїхали {km} км, залишилось {self.fuel:.1f} л")

car = Car("Skoda", 20)
car.drive(100)
car.drive(150)
car.drive(50)

class Employee:
    raise_percent = 10

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def apply_raise(self):
        self.salary = round(self.salary * (100 + Employee.raise_percent) / 100)

staff = [Employee("Оля", 20000), Employee("Тарас", 25000)]
Employee.raise_percent = 15
for e in staff:
    e.apply_raise()
    print(e.name, e.salary)

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name} — {self.price} грн"

class Cart:
    codes = {"SALE10": 10, "VIP20": 20}

    def __init__(self):
        self.items = []
        self.discount = 0

    def add(self, product, qty=1):
        self.items.append((product, qty))

    def apply_code(self, code):
        if code in Cart.codes:
            self.discount = Cart.codes[code]
            print(f"Код {code}: знижка {self.discount}%")
        else:
            print(f"Код {code} не діє")

    def total(self):
        s = 0
        for product, qty in self.items:
            s += product.price * qty
        return s * (100 - self.discount) / 100

    def __str__(self):
        lines = []
        for product, qty in self.items:
            lines.append(f"{product} x {qty}")
        lines.append(f"До сплати: {self.total():.2f} грн")
        return "\n".join(lines)

cart = Cart()
cart.add(Product("Чай", 89), 2)
cart.add(Product("Печиво", 54))
cart.apply_code("FREE")
cart.apply_code("SALE10")
print(cart)

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.available = True

    def __str__(self):
        status = "є" if self.available else "видана"
        return f"«{self.title}» ({self.author}) — {status}"

class Library:
    def __init__(self):
        self.books = []

    def add(self, book):
        self.books.append(book)

    def find(self, title):
        for book in self.books:
            if book.title == title:
                return book
        return None

    def take(self, title):
        book = self.find(title)
        if book is None:
            print(f"Книги «{title}» немає в каталозі")
        elif not book.available:
            print(f"«{title}» уже видана")
        else:
            book.available = False
            print(f"Ви взяли «{title}»")

    def show(self):
        for book in self.books:
            print(book)

lib = Library()
lib.add(Book("Кобзар", "Шевченко"))
lib.add(Book("Енеїда", "Котляревський"))
lib.take("Енеїда")
lib.take("Енеїда")
lib.take("Гаррі Поттер")
lib.show()

class Student:
    def __init__(self, name, grades):
        self.name = name
        self.grades = grades

    def average(self):
        return sum(self.grades) / len(self.grades)

class Group:
    def __init__(self, title):
        self.title = title
        self.students = []

    def add(self, student):
        self.students.append(student)

    def best(self):
        return max(self.students, key=lambda s: s.average())

    def report(self):
        print(f"Група {self.title}:")
        for s in sorted(self.students, key=lambda s: s.average(), reverse=True):
            print(f"  {s.name}: {s.average():.1f}")

g = Group("10-А")
g.add(Student("Оля", [10, 11, 12]))
g.add(Student("Тарас", [7, 9, 8]))
g.add(Student("Ніна", [12, 12, 11]))
g.report()
print("Найкраща:", g.best().name)

class Task:
    def __init__(self, title):
        self.title = title
        self.done = False

    def __str__(self):
        mark = "x" if self.done else " "
        return f"[{mark}] {self.title}"

class TodoList:
    def __init__(self):
        self.tasks = []

    def add(self, title):
        self.tasks.append(Task(title))

    def complete(self, number):
        if 1 <= number <= len(self.tasks):
            self.tasks[number - 1].done = True
        else:
            print(f"Немає задачі №{number}")

    def show(self):
        left = 0
        for i, t in enumerate(self.tasks, start=1):
            print(f"{i}. {t}")
            if not t.done:
                left += 1
        print("Залишилось:", left)

todo = TodoList()
todo.add("Купити хліб")
todo.add("Вивчити класи")
todo.add("Погуляти з собакою")
todo.complete(2)
todo.complete(7)
todo.show()
