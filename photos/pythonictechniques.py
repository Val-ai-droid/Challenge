print([n ** 2 for n in range(1, 11)])

celsius = [0, 20, 37, 100]
print([round(c * 9 / 5 + 32, 1) for c in celsius])

cities = ["Київ", "Ужгород", "Львів", "Чернігів", "Суми"]
print([c for c in cities if len(c) > 5])

prices = {"ноутбук": 32000, "мишка": 450, "монітор": 7800, "кабель": 120}
sale = {item: round(p * 0.85) for item, p in prices.items() if p > 1000}
print(sale)

names = ["Оля", "Олег", "Іра", "Ігор", "Тарас"]
print(sorted({name[0] for name in names}))

print(["парне" if n % 2 == 0 else n for n in range(1, 7)])

grades = [[10, 12], [8, 9, 11], [12]]
print([g for subject in grades for g in subject])

cart = {"хліб": (32, 2), "сир": (145, 1), "молоко": (42, 3)}
print(sum(price * qty for price, qty in cart.values()))

print([(r, c) for r in range(2) for c in range(3)])

m = [[1, 2, 3], [4, 5, 6]]
print([[row[i] for row in m] for i in range(3)])

g = (n for n in range(3))
print(sum(g))
print(sum(g))

shopping = ["молоко", "яйця", "хліб"]
for i, item in enumerate(shopping, start=1):
    print(f"{i}) {item}")

names = ["Оля", "Тарас"]
phones = ["093-111-22-33", "067-444-55-66"]
for name, phone in zip(names, phones):
    print(f"{name}: {phone}")

days = ["пн", "вт", "ср", "чт"]
temps = [7, 11, 9, 5]
weather = dict(zip(days, temps))
print("Найтепліше:", max(weather, key=weather.get))

orders = [350, 1200, 80, 990]
print(any(o > 1000 for o in orders))
print(all(o > 50 for o in orders))

answers = ["a", "c", "b", "d"]
key = ["a", "b", "b", "d"]
print("Правильних:", sum(a == k for a, k in zip(answers, key)))

def is_valid(login):
    return 3 <= len(login) <= 12 and all(ch.isascii() and ch.isalnum() for ch in login)


print(is_valid("olia2026"))
print(is_valid("оля!"))

words = ["кіт", "слон", "їжак", "бобер", "лис"]
print(sorted(words, key=lambda w: (len(w), w)))

items = [("олівець", 15), ("зошит", 32), ("ручка", 25)]
print(max(items, key=lambda item: item[1])[0])

queue = ["Оля", "Петро", "Іра", "Макс"]
current, *waiting = queue
print("Заходить:", current)
print("Чекають:", waiting)

*_, year = "12.11.2026".split(".")
print(year)

team_a = ["Оля", "Іра"]
team_b = ["Тарас"]
print([*team_a, "Макс", *team_b])

lines = ["Оля 7 9 10", "Петро 5 8"]
for line in lines:
    name, *scores = line.split()
    print(name, sum(int(s) for s in scores))

def evens(limit):
    n = 0
    while n <= limit:
        yield n
        n += 2


print(list(evens(10)))

def repeat_word(word, times):
    for _ in range(times):
        yield word


for w in repeat_word("Слава", 3):
    print(w)

def week():
    for day in ["понеділок", "вівторок", "середа", "четвер", "п'ятниця", "субота", "неділя"]:
        yield day


days = week()
print(next(days))
print(next(days))   

def prices_with_vat(prices):
    for p in prices:
        yield round(p * 1.2, 2)


print(round(sum(prices_with_vat([100, 49.99, 250])), 2))

def chunks(items, size):
    for start in range(0, len(items), size):
        yield items[start:start + size]


print(list(chunks([1, 2, 3, 4, 5], 2)))

def errors(path):
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.startswith("ERROR"):
                yield line.strip()


with open("log.txt", "w", encoding="utf-8") as f:
    f.write("OK вхід\nERROR диск\nOK вихід\nERROR мережа\n")

for e in errors("log.txt"):
    print(e)

with open("test.txt", "w", encoding="utf-8") as f:
    print(f.closed)
print(f.closed)

class Greeting:
    def __enter__(self):
        print("Привіт!")
        return self

    def __exit__(self, exc_type, exc, tb):
        print("Бувай!")


with Greeting():
    print("Як справи?")

with open("names.txt", "w", encoding="utf-8") as f:
    f.write("оля\nтарас\n")

with open("names.txt", encoding="utf-8") as src, open("names_title.txt", "w", encoding="utf-8") as dst:
    for line in src:
        dst.write(line.title())

with open("names_title.txt", encoding="utf-8") as f:
    print(f.read().strip())

class Banner:
    def __init__(self, width):
        self.width = width

    def __enter__(self):
        print("*" * self.width)
        return self

    def __exit__(self, exc_type, exc, tb):
        print("*" * self.width)


with Banner(12):
    print("Розпродаж!")

from contextlib import contextmanager


@contextmanager
def banner(width):
    print("*" * width)
    yield
    print("*" * width)


with banner(12):
    print("Розпродаж!")

def stars(func):
    def wrapper():
        print("***")
        func()
        print("***")
    return wrapper


@stars
def news():
    print("Новини дня")


news()

def twice(func):
    def wrapper():
        func()
        func()
    return wrapper


@twice
def cheer():
    print("Гол!")


cheer()

def uppercase(func):
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs).upper()
    return wrapper


@uppercase
def greet(name):
    return f"привіт, {name}"


print(greet("тарас"))

def announce(func):
    def wrapper(*args, **kwargs):
        print("Запускаю", func.__name__)
        return func(*args, **kwargs)
    return wrapper


@announce
def area(w, h):
    return w * h


print(area(3, 4))

from functools import wraps


def log(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print("Виклик", func.__name__)
        return func(*args, **kwargs)
    return wrapper


@log
def square(x):
    """Повертає квадрат числа."""
    return x * x


print(square(5))
print(square.__name__)
print(square.__doc__)

def positive_only(func):
    def wrapper(*args):
        if any(a < 0 for a in args):
            print("Помилка: від'ємні числа")
            return None
        return func(*args)
    return wrapper


@positive_only
def add(a, b):
    return a + b


print(add(2, 3))
print(add(2, -3))

def triangle_area(base, height):
    return base * height / 2


print(triangle_area(6, 4))


subjects = ["математика", "історія"]
marks = [11, 9]
for subject, mark in zip(subjects, marks):
    print(f"{subject}: {mark}")

day = "нд"
if day in ("сб", "нд"):
    print("Вихідний")

words = ["кіт", "слон", "миша"]
result = [w.upper() for w in words if len(w) > 3]
print(result)

FREE_DELIVERY_FROM = 1000
DELIVERY_RATE = 0.05

total = 500
delivery = total * DELIVERY_RATE if total < FREE_DELIVERY_FROM else 0
print(f"Доставка: {delivery} грн")

def grade_word(g):
    if g >= 10:
        return "високий"
    if g >= 7:
        return "достатній"
    return "початковий"


for g in [11, 8, 3]:
    print(g, grade_word(g))

    words = ["Python", "це", "легко"]
print([len(w) for w in words])

names = ["Оля", "Іра"]
grades = [11, 12]
print({name: grade for name, grade in zip(names, grades)})

grades = [9, 11, 12, 7]
print(any(g == 12 for g in grades))

route = ["Київ", "Житомир", "Рівне", "Львів"]
start, *stops, end = route
print("Звідки:", start)
print("Зупинки:", stops)
print("Куди:", end)

emails = ["olia@gmail.com", "taras@ukr.net", "ira@gmail.com", "max@i.ua"]
domains = {e.split("@")[1] for e in emails}
print(sorted(domains))

weeks = [[3, -1, 4, 0], [-2, 5, 1, -3]]
print([t for week in weeks for t in week if t < 0])

cart = [("хліб", 32, 2), ("кава", 210, 1), ("яблука", 45, 3)]
print("Разом:", sum(price * qty for _, price, qty in cart), "грн")

names = ["Оля", "Тарас", "Іра"]
scores = [87, 95, 91]
ranking = sorted(zip(names, scores), key=lambda p: p[1], reverse=True)
for place, (name, score) in enumerate(ranking, start=1):
    print(f"{place}. {name} — {score}")

def squares_until(limit):
    n = 1
    while n * n <= limit:
        yield n * n
        n += 1


print(list(squares_until(50)))

def announce(func):
    def wrapper(*args, **kwargs):
        print("Починаю:", func.__name__)
        result = func(*args, **kwargs)
        print("Готово:", func.__name__)
        return result
    return wrapper


@announce
def make_tea(sugar):
    return f"Чай з {sugar} ложками цукру"


print(make_tea(2))

text = "кіт сидить на вікні а кіт дивиться на пташку"
lengths = {w: len(w) for w in set(text.split())}
top = sorted(lengths.items(), key=lambda p: (-p[1], p[0]))[:3]
for word, n in top:
    print(word, n)

def read_scores(path):
    with open(path, encoding="utf-8") as f:
        for line in f:
            name, score = line.strip().split(",")
            yield name, int(score)


with open("scores.csv", "w", encoding="utf-8") as f:
    f.write("Оля,87\nТарас,95\nІра,91\n")

name, score = max(read_scores("scores.csv"), key=lambda p: p[1])
print(f"Переможець: {name} ({score})")

class Report:
    def __init__(self, title):
        self.title = title
        self.lines = []

    def add(self, line):
        self.lines.append(line)

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        print(self.title)
        for i, line in enumerate(self.lines, start=1):
            print(f"{i}. {line}")
        print("Усього:", len(self.lines))


with Report("Покупки") as r:
    r.add("хліб")
    r.add("молоко")

PASS_MARK = 10

names = ["Оля", "Іра", "Тарас"]
scores = [7, 12, 10]
passed = [f"{name} ({score})" for name, score in zip(names, scores) if score >= PASS_MARK]
print(", ".join(passed))

def safe(func):
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            print(f"Помилка у {func.__name__}: {e}")
            return None
    return wrapper


@safe
def divide(a, b):
    return a / b


print(divide(10, 2))
print(divide(1, 0))



