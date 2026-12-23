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
