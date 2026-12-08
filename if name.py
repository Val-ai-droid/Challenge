from pathlib import Path

import numbers

Path("greetings.py").write_text(
    'def hello(name):\n   return f"Hello, {name}!"\n',
)

import greetings

print(greetings.hello("Olga"))
print(greetings.hello("Taras"))

from pathlib import Path

Path("weather.py").write_text(
    'print("Module weather loading...")\nCITY = "Lviv"\n',
    encoding="utf-8",
)

import weather
import weather
print("City:", weather.CITY)

def with_vat(price):
    return round(price *1.2, 2)


def main():
    print("Module check:")
    print(with_vat(100))
    print(with_vat(49.99))


if __name__ == "__main__":
    main()

from pathlib import Path

Path("tools.py").write_text(
    'def double(x):\n    return x * 2\n\nif __name__ == "__main__":\n  print("Tekst:", double(5))\n',
    encoding="utf-8",
)

import tools

print("Main program:", tools.double(21))

print("Name:", __name__)
if __name__ == "__main__":
    print("Launched directly")

def average(grades):
    return round(sum(grades) / len(grades), 1)

def best(grades):
    return max(grades)

if __name__ == "__main__":
    marks =[10, 8, 11, 12]
    print("Average:", average(marks))
    print("Best:", best(marks))

def km_to_miles(km):
    return round(km * 0.621, 1)


def main():
    print(km_to_miles(10))


if __name__ == "__main__":
    main()

import random
from pathlib import Path

Path("dice.py").write_text(
    'import random\n\ndef roll():\n    return random.randint(1, 6)\n',
    encoding="utf-8",
)

import dice 

random.seed(1)
print(dice.roll())

def uah_to_usd(uah, rate=41.5):
    return round(uah / rate, 2)

def usd_to_uah(usd, rate=41.5):
    return round(usd * rate, 2)


if __name__ == "__main__":
    print("1000 uah =", uah_to_usd(1000), "$")
    print("50 $ =", usd_to_uah(50), "uah")
    


