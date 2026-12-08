from pathlib import Path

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

    

