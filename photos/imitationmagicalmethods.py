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

class Device:
    def __init__(self, name):
        self.name = name

    def turn_on(self):
        print(f"{self.name}: увімкнено")

class Phone(Device):
    def call(self, number):
        print(f"{self.name}: дзвоню на {number}")

class Laptop(Device):
    def code(self):
        print(f"{self.name}: пишу код на Python")

phone = Phone("Телефон")
laptop = Laptop("Ноутбук")
phone.turn_on()
phone.call("0501234567")
laptop.turn_on()
laptop.code()

class A:
    sound = "а-а"

    def hello(self):
        print("Привіт від A:", self.sound)

class B(A):
    sound = "бе-бе"

A().hello()
B().hello()

class WrongAge(Exception):
    pass

def check_age(age):
    if not 0 <= age <= 120:
        raise WrongAge(f"Неможливий вік: {age}")
    print("Вік", age, "— ок")

for age in [25, -3, 200]:
    try:
        check_age(age)
    except WrongAge as e:
        print("Помилка:", e)

class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print(f"{self.name} видає звук")

class Bird(Animal):
    def speak(self):
        print(f"{self.name}: Цвірінь!")

Animal("Їжак").speak()
Bird("Кеша").speak()

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Student(Person):
    def __init__(self, name, age, grade):
        super().__init__(name, age)
        self.grade = grade

s = Student("Оля", 15, 9)
print(f"{s.name}, {s.age} р., {s.grade} клас")
class Person:
    def __init__(self, name):
        self.name = name

    def info(self):
        return f"Ім'я: {self.name}"

class Teacher(Person):
    def __init__(self, name, subject):
        super().__init__(name)
        self.subject = subject

    def info(self):
        return super().info() + f", предмет: {self.subject}"

print(Person("Ірина").info())
print(Teacher("Ірина", "історія").info())

class Pet:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Cat(Pet):
    def __init__(self, name, age, color):
        super().__init__(name, age)
        self.color = color

c = Cat("Мурка", 2, "сіра")
print(c.name, c.age, c.color)

class Customer:
    def __init__(self, name):
        self.name = name

    def price(self, amount):
        return amount

class VipCustomer(Customer):
    def price(self, amount):
        return super().price(amount) * 0.85

print(Customer("Оля").price(1000))
print(VipCustomer("Ігор").price(1000))

class Cat:
    def speak(self):
        return "Мяу"

class Dog:
    def speak(self):
        return "Гав"

class Cow:
    def speak(self):
        return "Му"

for animal in [Cat(), Dog(), Cow()]:
    print(animal.speak())

class CashPayment:
    def pay(self, amount):
        print(f"Готівкою: {amount} грн")

class CardPayment:
    def pay(self, amount):
        print(f"Карткою: {amount} грн (комісія {amount / 100} грн)")

for method in [CashPayment(), CardPayment()]:
    method.pay(250)


class Vehicle:
    pass

class Car(Vehicle):
    pass

car = Car()
print(isinstance(car, Car))
print(isinstance(car, Vehicle))
print(isinstance(car, str))
print(isinstance("car", str))

def count_types(items):
    strings = numbers = other = 0
    for x in items:
        if isinstance(x, str):
            strings += 1
        elif isinstance(x, (int, float)) and not isinstance(x, bool):
            numbers += 1
        else:
            other += 1
    print(f"рядків: {strings}, чисел: {numbers}, інше: {other}")

count_types([1, "a", 2.5, None, "b", True, [3]])

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def bonus(self):
        return self.salary * 0.1

class Manager(Employee):
    def bonus(self):
        return super().bonus() + 2000

staff = [Employee("Оля", 20000), Employee("Тарас", 30000), Manager("Ігор", 40000)]
total = 0
for person in staff:
    print(person.name, person.bonus())
    total += person.bonus()
print("Разом бонусів:", total)

import math

class Circle:
    def __init__(self, r):
        self.r = r

    @property
    def diameter(self):
        return self.r * 2

    @property
    def area(self):
        return round(math.pi * self.r ** 2, 2)

c = Circle(2)
print(c.diameter, c.area)

class Person:
    def __init__(self, first, last):
        self.first = first
        self.last = last

    @property
    def full_name(self):
        return f"{self.first} {self.last}"

p1 = Person("Леся", "Українка")
print(p1.full_name)
p1.first = "Лариса"
print(p1.full_name)

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value <= 0:
            raise ValueError("Ціна має бути більшою за 0")
        self._price = value

pen = Product("Ручка", 20)
for new_price in [50, -10]:
    try:
        pen.price = new_price
        print("Нова ціна:", pen.price)
    except ValueError as e:
        print("Помилка:", e)
print("Залишилась ціна:", pen.price)

class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("Нижче абсолютного нуля не буває")
        self._celsius = value

    @property
    def fahrenheit(self):
        return self._celsius * 9 / 5 + 32

t = Temperature(0)
t.celsius = 25
print(t.celsius, t.fahrenheit)
try:
    t.celsius = -300
except ValueError as e:
    print("Помилка:", e)

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self._balance = balance

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        self._balance += amount

    def withdraw(self, amount):
        if amount > self._balance:
            raise ValueError("Недостатньо коштів")
        self._balance -= amount

acc = BankAccount("Оля", 300)
acc.deposit(200)
try:
    acc.withdraw(1000)
except ValueError as e:
    print("Помилка:", e)
try:
    acc.balance = 10 ** 6
except AttributeError:
    print("Баланс напряму змінювати не можна")
print("Баланс:", acc.balance)

class Book:
    def __init__(self, title):
        self.title = title

    def __repr__(self):
        return f"Book('{self.title}')"

print([Book("Кобзар"), Book("Енеїда")])

class Money:
    def __init__(self, amount, currency):
        self.amount = amount
        self.currency = currency

    def __eq__(self, other):
        return self.amount == other.amount and self.currency == other.currency

print(Money(100, "грн") == Money(100, "грн"))
print(Money(100, "грн") == Money(100, "USD"))
print(Money(100, "грн") == Money(50, "грн"))

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __lt__(self, other):
        return self.price < other.price

goods = [Product("Кава", 289), Product("Хліб", 32), Product("Сир", 145)]
for pr in sorted(goods):
    print(pr.name, pr.price)
print("Найдорожчий:", max(goods).name)

class Time:
    def __init__(self, hours, minutes):
        self.hours = hours
        self.minutes = minutes

    def total(self):
        return self.hours * 60 + self.minutes

    def __repr__(self):
        return f"{self.hours:02d}:{self.minutes:02d}"

    def __eq__(self, other):
        return self.total() == other.total()

    def __lt__(self, other):
        return self.total() < other.total()

schedule = [Time(14, 30), Time(9, 5), Time(11, 0)]
print(sorted(schedule))
print(Time(9, 5) in schedule)

class Library:
    def __init__(self, books):
        self.books = books

    def __len__(self):
        return len(self.books)

lib = Library(["Кобзар", "Енеїда", "Захар Беркут"])
print(f"У бібліотеці {len(lib)} книжки")

class ShoppingList:
    def __init__(self):
        self.items = []

    def add(self, item):
        self.items.append(item)

    def __contains__(self, item):
        return item in self.items

sl = ShoppingList()
sl.add("молоко")
sl.add("яйця")
print("яйця" in sl)
print("борошно" in sl)

class Distance:
    def __init__(self, km):
        self.km = km

    def __add__(self, other):
        return Distance(self.km + other.km)

    def __str__(self):
        return f"{self.km} км"

route = Distance(3.5) + Distance(7) + Distance(2)
print("Маршрут:", route)

class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

s = Vector(1, 2) + Vector(3, 4)
print(s)
print(s == Vector(4, 6))

class Team:
    def __init__(self, name, players):
        self.name = name
        self.players = players

    def __len__(self):
        return len(self.players)

    def __contains__(self, player):
        return player in self.players

    def __add__(self, other):
        return Team(f"{self.name} + {other.name}", self.players + other.players)

a = Team("Червоні", ["Оля", "Тарас"])
b = Team("Сині", ["Ніна", "Ігор", "Петро"])
united = a + b
print(united.name, len(united))
print("Ігор" in united, "Марко" in united)
print(len(a), len(b))

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    @classmethod
    def from_string(cls, text):
        x, y = text.split(",")
        return cls(int(x), int(y))

pt = Point.from_string("3,4")
print(pt.x, pt.y)

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    @classmethod
    def from_dict(cls, d):
        return cls(d["name"], d["price"])

tea = Product.from_dict({"name": "Чай", "price": 89})
print(tea.name, tea.price)

class Converter:
    @staticmethod
    def km_to_miles(km):
        return round(km * 0.621371, 2)

    @staticmethod
    def kg_to_lb(kg):
        return round(kg * 2.20462, 2)

print(Converter.km_to_miles(42.195))
print(Converter.kg_to_lb(70))

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    @classmethod
    def square(cls, side):
        return cls(side, side)

    def area(self):
        return self.width * self.height

print(Rectangle.square(6).area())
print(Rectangle(3, 4).area())

class Grade:
    def __init__(self, subject, score):
        self.subject = subject
        self.score = score

    @staticmethod
    def is_valid(score):
        return 1 <= score <= 12

    @classmethod
    def from_string(cls, text):
        subject, score = text.split(":")
        score = int(score)
        if not cls.is_valid(score):
            raise ValueError(f"Неможливий бал: {score}")
        return cls(subject, score)

for line in ["Математика:11", "Фізика:15"]:
    try:
        g = Grade.from_string(line)
        print(g.subject, g.score)
    except ValueError as e:
        print("Помилка:", e)

from dataclasses import dataclass

@dataclass
class Book:
    title: str
    author: str
    year: int

print(Book("Кобзар", "Шевченко", 1840))

from dataclasses import dataclass

@dataclass
class Item:
    name: str
    price: int
    qty: int = 1

    def total(self):
        return self.price * self.qty

print(Item("Зошит", 25).total(), Item("Ручка", 18, 4).total())

from dataclasses import dataclass

@dataclass
class Color:
    r: int
    g: int
    b: int

red = Color(255, 0, 0)
print(red == Color(255, 0, 0))
print(red == Color(0, 0, 255))

from dataclasses import dataclass, field

@dataclass
class Student:
    name: str
    grades: list = field(default_factory=list)

    def add(self, grade):
        self.grades.append(grade)

    def average(self):
        return sum(self.grades) / len(self.grades)

s = Student("Ніна")
for g in [9, 11, 10]:
    s.add(g)
print(s)
print(s.average())

from dataclasses import dataclass

@dataclass(order=True)
class Score:
    points: int
    player: str

scores = [Score(120, "Оля"), Score(340, "Тарас"), Score(95, "Ніна"), Score(210, "Ігор")]
for place, s in enumerate(sorted(scores, reverse=True), start=1):
    print(f"{place}. {s.player} — {s.points}")

class Vehicle:
    def __init__(self, name):
        self.name = name

    def move(self):
        print(f"{self.name} їде")

class Car(Vehicle):
    pass

class Boat(Vehicle):
    def move(self):
        print(f"Човен «{self.name}» пливе")

Car("Skoda").move()
Boat("Чайка").move()

for x in [5, "кіт", 2.5, [1, 2], None]:
    print(type(x).__name__, isinstance(x, str))

class Bookshelf:
    def __init__(self):
        self.books = []

    def add(self, title):
        self.books.append(title)

    def __len__(self):
        return len(self.books)

shelf = Bookshelf()
shelf.add("Тигролови")
shelf.add("Маруся Чурай")
print(len(shelf))

from dataclasses import dataclass

@dataclass
class City:
    name: str
    region: str

a = City("Умань", "Черкаська")
print(a)
print(a == City("Умань", "Черкаська"))

import math

class Shape:
    def area(self):
        return 0

class Rectangle(Shape):
    def __init__(self, w, h):
        self.w = w
        self.h = h

    def area(self):
        return self.w * self.h

class Circle(Shape):
    def __init__(self, r):
        self.r = r

    def area(self):
        return math.pi * self.r ** 2

class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return self.base * self.height / 2

shapes = [Rectangle(3, 4), Circle(2), Triangle(6, 5)]
total = 0
for s in shapes:
    print(type(s).__name__, round(s.area(), 2))
    total += s.area()
print("Разом:", round(total, 2))

class Employee:
    def __init__(self, name, rate):
        self.name = name
        self.rate = rate

    def salary(self):
        return self.rate

class Manager(Employee):
    def salary(self):
        return super().salary() + 5000

class Intern(Employee):
    def salary(self):
        return self.rate // 2

staff = [Employee("Оля", 25000), Manager("Ігор", 30000), Intern("Марко", 16000)]
total = 0
for e in staff:
    print(f"{e.name}: {e.salary()} грн")
    total += e.salary()
print("Фонд:", total, "грн")

class Money:
    def __init__(self, amount, currency):
        self.amount = amount
        self.currency = currency

    def __add__(self, other):
        if self.currency != other.currency:
            raise ValueError(f"Не можна додати {self.currency} і {other.currency}")
        return Money(self.amount + other.amount, self.currency)

    def __eq__(self, other):
        return self.amount == other.amount and self.currency == other.currency

    def __repr__(self):
        return f"{self.amount} {self.currency}"

total = Money(100, "грн") + Money(50, "грн")
print(total)
print(total == Money(150, "грн"))
try:
    print(Money(100, "грн") + Money(10, "USD"))
except ValueError as e:
    print("Помилка:", e)

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price
        self.discount = 0

    @property
    def discount(self):
        return self._discount

    @discount.setter
    def discount(self, value):
        if not 0 <= value <= 90:
            raise ValueError("Знижка має бути від 0 до 90%")
        self._discount = value

    @property
    def final_price(self):
        return self.price * (100 - self._discount) / 100

boots = Product("Черевики", 2400)
boots.discount = 25
print(boots.final_price)
try:
    boots.discount = 95
except ValueError as e:
    print("Помилка:", e)
print(boots.discount, boots.final_price)

class Movie:
    def __init__(self, title, year, rating):
        self.title = title
        self.year = year
        self.rating = rating

    @classmethod
    def from_string(cls, line):
        title, year, rating = line.split(";")
        return cls(title, int(year), float(rating))

    def __str__(self):
        return f"{self.title} ({self.year}) — {self.rating}"

data = ["Мавка;2023;8.1", "Фільм А;2020;6.4", "Фільм Б;2025;8.7"]
movies = [Movie.from_string(line) for line in data]
for m in movies:
    if m.rating >= 8:
        print(m)

from dataclasses import dataclass

@dataclass(order=True)

class Pupil:
    average: float
    name: str

pupils = [Pupil(9.5, "Оля"), Pupil(11.2, "Ніна"), Pupil(7.8, "Тарас"),
          Pupil(10.4, "Ігор"), Pupil(8.9, "Марко")]
top = sorted(pupils, reverse=True)[:3]
for p in top:
    print(p.name, p.average)

class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self._balance = balance

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Сума має бути додатною")
        self._balance += amount

    def month_end(self):
        pass

    def __str__(self):
        return f"{type(self).__name__} {self.owner}: {self._balance:.2f} грн"

class SavingsAccount(Account):
    def __init__(self, owner, balance=0, rate=1.5):
        super().__init__(owner, balance)
        self.rate = rate

    def month_end(self):
        self._balance = round(self._balance * (100 + self.rate) / 100, 2)

accounts = [Account("Оля", 1000), SavingsAccount("Тарас", 10000, 2), SavingsAccount("Ніна", 5000)]
accounts[0].deposit(500)
for acc in accounts:
    acc.month_end()
    print(acc)

from dataclasses import dataclass

@dataclass
class Product:
    name: str
    price: float

class Cart:
    def __init__(self, products=None):
        self.products = products if products is not None else []

    def add(self, product):
        self.products.append(product)

    def __len__(self):
        return len(self.products)

    def __contains__(self, name):
        for pr in self.products:
            if pr.name == name:
                return True
        return False

    def __add__(self, other):
        return Cart(self.products + other.products)

    def total(self):
        s = 0
        for pr in self.products:
            s += pr.price
        return s

olia = Cart()
olia.add(Product("Чипси", 52))
olia.add(Product("Сік", 45))
taras = Cart()
taras.add(Product("Піца", 189))
party = olia + taras
print("Товарів:", len(party))
print("Піца" in party, "Торт" in party)
print("Разом:", party.total(), "грн")
print(len(olia), len(taras))

class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "..."

class Lion(Animal):
    def speak(self):
        return "Рррр!"

class Parrot(Animal):
    def speak(self):
        return f"{self.name} хороший!"

class Fish(Animal):
    pass

zoo = [Lion("Сімба"), Parrot("Кеша"), Fish("Немо"), Lion("Нала"), Parrot("Гоша")]
counts = {}
for a in zoo:
    print(f"{a.name}: {a.speak()}")
    kind = type(a).__name__
    counts[kind] = counts.get(kind, 0) + 1
print(counts)
birds = 0
for a in zoo:
    if isinstance(a, Parrot):
        birds += 1
print("Птахів:", birds)

class Time:
    def __init__(self, hours, minutes):
        self.hours = hours
        self.minutes = minutes

    def to_minutes(self):
        return self.hours * 60 + self.minutes

    def __add__(self, minutes):
        total = (self.to_minutes() + minutes) % (24 * 60)
        return Time(total // 60, total % 60)

    def __lt__(self, other):
        return self.to_minutes() < other.to_minutes()

    def __eq__(self, other):
        return self.to_minutes() == other.to_minutes()

    def __repr__(self):
        return f"{self.hours:02d}:{self.minutes:02d}"

start = Time(22, 50)
print(start + 90)
print(Time(8, 0) + 45 == Time(8, 45))
lessons = [Time(13, 15), Time(8, 30), Time(10, 5), Time(8, 30) + 50]
print(sorted(lessons))





