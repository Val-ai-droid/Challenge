bill = float(input("Сума рахунку, грн: "))
tip_percent = int(input("Чайові, %: "))
people = int(input("Скільки людей: "))

tip = bill * tip_percent / 100
total = bill + tip
per_person = total / people

print(f"Чайові: {tip:.2f} грн")
print(f"Разом: {total:.2f} грн")
print(f"З кожного: {per_person:.2f} грн")

bill = float(input("Сума рахунку, грн: "))
print(f"Рахунок: {bill:.2f} грн")

bill = float(input("Сума рахунку, грн: "))
print(f"Рахунок: {bill:.2f} грн")

bill = float(input("Сума рахунку, грн: "))
tip_percent = int(input("Чайові, %: "))
tip = bill * tip_percent / 100
print(f"Чайові: {tip:.2f} грн")

bill = float(input("Сума рахунку, грн: "))
tip_percent = int(input("Чайові, %: "))
people = int(input("Скільки людей: "))
total = bill + bill * tip_percent / 100
print(f"З кожного: {total / people:.2f} грн")

import math
per_person = 1375 / 4
print(f"З кожного (заокруглено): {math.ceil(per_person)} грн")

import random

random.seed(5)  # прибери цей рядок, щоб число щоразу було нове
secret = random.randint(1, 100)
attempts = 0

print("Я загадав число від 1 до 100. Вгадай!")
while True:
    guess = int(input("Твоє число: "))
    attempts += 1
    if guess < secret:
        print("Більше!")
    elif guess > secret:
        print("Менше!")
    else:
        print(f"Вгадав за {attempts} спроб!")
        break

secret = 42
guess = int(input("Твоє число: "))
if guess == secret:
    print("Вгадав!")
else:
    print("Не вгадав")

secret = 42
guess = int(input("Твоє число: "))
if guess < secret:
    print("Більше!")
elif guess > secret:
    print("Менше!")
else:
    print("Вгадав!")   

secret = 42
attempts = 0
while True:
    guess = int(input("Твоє число: "))
    attempts += 1
    if guess < secret:
        print("Більше!")
    elif guess > secret:
        print("Менше!")
    else:
        print(f"Вгадав за {attempts} спроб!")
        break

secret = 42
for attempt in range(1, 6):
    guess = int(input(f"Спроба {attempt}: "))
    if guess == secret:
        print("Вгадав!")
        break
    print("Більше!" if guess < secret else "Менше!")
else:
    print(f"Програв! Число було {secret}")   

    todos = []

while True:
    print("\n1 — показати  2 — додати  3 — виконано  0 — вихід")
    choice = input("Вибір: ")
    if choice == "1":
        if not todos:
            print("Список порожній")
        for i, item in enumerate(todos, start=1):
            print(f"{i}. {item}")
    elif choice == "2":
        todos.append(input("Нова справа: "))
        print("Додано!")
    elif choice == "3":
        number = int(input("Номер виконаної справи: "))
        if 1 <= number <= len(todos):
            done = todos.pop(number - 1)
            print(f"Виконано: {done}")
        else:
            print("Немає такого номера")
    elif choice == "0":
        print("Бувай!")
        break
    else:
        print("Невідома команда")

todos = []
todos.append("Купити хліб")
todos.append("Зробити домашку")
for i, item in enumerate(todos, start=1):
    print(f"{i}. {item}")  

    todos = []
while True:
    choice = input("Вибір (2 — додати, 0 — вихід): ")
    if choice == "2":
        todos.append(input("Нова справа: "))
    elif choice == "0":
        break
print(todos)

todos = []
while True:
    choice = input("Вибір (2 — додати, 0 — вихід): ")
    if choice == "2":
        todos.append(input("Нова справа: "))
    elif choice == "0":
        break
print(todos)

todos = ["Купити хліб", "Зробити домашку"]
number = int(input("Номер виконаної справи: "))
if 1 <= number <= len(todos):
    print("Виконано:", todos.pop(number - 1))
else:
    print("Немає такого номера")
print(todos)

text = """Python простий. Python потужний. Я вчу Python щодня!
Щодня я пишу код, і код стає кращим."""

clean = text.lower()
for mark in ".,!?":
    clean = clean.replace(mark, "")
words = clean.split()

counts = {}
for word in words:
    counts[word] = counts.get(word, 0) + 1

sentences = text.count(".") + text.count("!") + text.count("?")
top = sorted(counts.items(), key=lambda pair: pair[1], reverse=True)[:3]

print("Символів:", len(text))
print("Слів:", len(words))
print("Речень:", sentences)
print("Найчастіші слова:")
for word, n in top:
    print(f"  {word} — {n}")

text = "Я люблю Python. Python класний!"
print("Символів:", len(text))
print("Слів:", len(text.split()))

text = "Я люблю Python. Python класний!"
print("Символів:", len(text))
print("Слів:", len(text.split()))

words = "я люблю python python класний".split()
counts = {}
for word in words:
    counts[word] = counts.get(word, 0) + 1
print(counts)

counts = {"я": 1, "люблю": 1, "python": 2, "класний": 1}
best = max(counts, key=counts.get)
print(f"Найчастіше: {best} ({counts[best]} рази)")


