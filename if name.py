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
