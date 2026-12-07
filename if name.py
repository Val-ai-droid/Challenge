from pathlib import Path

Path("greetings.py").write_text(
    'def hello(name):\n   return f"Hello, {name}!"\n',
)

import greetings

print(greetings.hello("Olga"))
print(greetings.hello("Taras"))


