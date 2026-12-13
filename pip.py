from pathlib import Path
Path("requirements.txt").write_text("requests==2.32.3\nflask==3.1.0\n", encoding="utf-8")
for line in Path("requirements.txt").read_text(encoding="utf-8").splitlines():
    name, version = line.split("==")
    print(f"{name:<10} version {version}")

try:
    import magic_cats
except ModuleNotFoundError as e:
    print("Error:", e)
    print("Install it using a command: pip install magic_cats") 

try:
    import fancy_colors
    has_colors =True
except ModuleNotFoundError:
    has_colors = False

if has_colors:
    print("Generating a color-coded report")
else:
    print("Library fancy_colors is missing-outputting plain text")  

import sys

print("Python version:", sys.version_info.major)
print("Python version:", sys.version_info >= (3, 10))

deps =["requests==2.32.3", "pandas==2.2.3", "flask==3.1.0"]
for line in deps:
    name, version = line.split("==")
    print(f"{name}: {version}")

advice = {"charts": "matplotlib", "tables": "pandas", "web": "flask", "bots": "aiogram"}
goal = input("What do you want to do?")
print("Try:", advice.get(goal, "I don't know of such a problem"))

try:
    import super_charts
except ModuleNotFoundError as e:
    print(f"Module {e.name} not established")

from pathlib import Path

Path("requirements.txt").write_text("requests==2.32.3\nflask==3.1.0\npytest==8.3.4\n", encoding="utf-8")
lines = Path("requirements.txt").read_text(encoding="utf-8").splitlines()
print("Dependencies:", len(lines))

import json

deps = {}
for line in ["requests==2.32.3", "flask==3.1.0"]:
    name, version = line.split("==")
    deps[name] = version
with open("deps.json", "w", encoding="utf-8") as f:
    json.dump(deps, f, indent=2)
with open("deps.json", "r", encoding="utf-8") as f:
    loader = json.load(f)
print("flask:", loader["flask"])

import math as m

print(m.hypot(6, 8))

from random import choice, seed

seed(4)
films = ["Shadows of forgottenn ancestors", "Cyborgs", "Mavka", "Dovbush"]
print("We are watching:", choice(films))

from datetime import date

print((date(2026, 11, 12) - date(2026, 3, 8)).days)

from collections import Counter

basket = ["apple", "banana", "apple", "pear", "apple", "banana"]
print(dict(Counter(basket)))

from datetime import date

DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
deadline = [date(2026, 11, 20), date(2026, 11, 23), date(2026, 12, 1)]
for d in deadline:
    print(f"{d:%d.%m} - {DAYS[d.weekday()]}")

import random

random.seed(49)
numbers = random.sample(range(1, 50), 6)
print(sorted(numbers))

from collections import defaultdict

purchases =[("bread", 32), ("coffee", 210), ("bread", 32), ("cheess", 145), ("coffee", 210)]
spent = defaultdict(int)
for item, price in purchases:
    spent[item] += price
for item, total in spent.items():
    print(f"{item}: {total} uah")    

from collections import namedtuple

Student = namedtuple("Student", "name grade")
group = [Student("Olga", 11), Student("Petro", 9), Student("Ira", 12), Student("Maksym", 10)]
good = [s for s in group if s.grade >= 10]
for s in sorted(good, key=lambda s: s.grade, reverse=True):
        print(s.name, s.grade)

from datetime import date

today = date(2026, 11, 12)
day, month = input("Birthday(DD.MM):").split(".")
bday = date(today.year, int(month), int(day))
if bday < today:
    bday = date(today.year + 1, int(month), int(day))
print("Days until the holiday:", (bday - today).days)

import string

password = "Kvitka#2026"
has_lower = has_upper = has_digit = has_punct = False
for ch in password:
    if ch in string.ascii_lowercase:
        has_lower = True
    elif ch in string.ascii_uppercase:
        has_upper = True
    elif ch in string.digits:
        has_digit = True
    elif ch in string.punctuation:
        has_punct = True
print("Lowercase letters:", has_lower)
print("Upper letters:", has_upper)
print("Numbers:", has_digit)
print("Special characters:", has_punct)

from datetime import date, timedelta

DAYS = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]
start = date(2026, 11, 16)
for i in range(5):
    d = start + timedelta(days=i)
    print(DAYS[d.weekday()], d.strftime("%d.%m"))

import string
from collections import Counter

text = "Coffee, coffee and coffee again! Tea? Tea is also good, but coffee is better."
clean = "".join([ch for ch in text.lower() if ch not in string.punctuation])
top = Counter(clean.split()).most_common(3)
for word, n in top:
    print(word, n)

import random
from collections import Counter

random.seed(1)
rolls = Counter()
for _ in range(600):
    rolls[random.randint(1, 6)] += 1
for face in range(1, 7):
    print(f"{face}: {rolls[face]}")

from datetime import date, timedelta

today = date(2026, 11, 12)
loans = [("Kobzar", date(2026, 10, 20)), ("Zahar Berkut", date(2026, 11, 5)), ("Tiger Catchers", date(2026,11, 12))]
for title, taken in loans:
    due = taken + timedelta(days=14)
    if due < today:
        print(f"{title}: overdue by {(today - due).days} days. (it was nacessary to {due:%d.%m})")

from collections import Counter


def report(grades):
    avg = round(sum(grades) / len(grades), 1)
    top = Counter(grades).most_common(1)[0][0]
    return f"Ratings: {len(grades)}, average: {avg}, most frequent: {top}"

def main():
    print(report([11, 9, 11, 12, 9]))

if __name__ == "__main__":
    main()
        