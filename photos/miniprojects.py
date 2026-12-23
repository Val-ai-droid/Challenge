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