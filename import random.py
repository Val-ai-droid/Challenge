import random

random.seed(42)
print(random.randint(1, 100), random.randint(1, 100))
random.seed(42)
print(random.randint(1, 100),random.randint(1, 100))

import random

random.seed(7)
menu = ["borscht", "dumplings", "scumbags", "cabbage rols"]
print(random.choice(menu))
random.shuffle(menu)
print(menu)
print(random.sample(range(1, 50), 6))

import random 

random.seed(3)
temp = random.uniform(15, 25)
print("Temperature:", round(temp, 1))
print("From 0 to 1:", round(random.random(), 3))

import math
print("Boxes:", math.ceil(20 / 6))

import math

a, b = 45, 60
d = math.gcd(a,b)
print(f"{a}/{b} = {a // d}/{b // d}")

import random

random.seed(5)
print(random.randint(1, 6), random.randint(1, 6), random.randint(1, 6))

import random

random.seed(10)
players = ["Olga", "Petro", "Ira", "Maksym", "Sofiya"]
print("Winner:", random.choice(players))

import random

random.seed(3)
for _ in range(3):
    a = random.randint(2, 9)
    b = random.randint(2, 9)
    print(f"{a} x {b} = {a * b}")

import math

price = 19.99 * (1 - 0.10)
print(math.isclose(price, 17.991))









