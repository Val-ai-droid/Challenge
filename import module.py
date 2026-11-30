import math

print(math.sqrt(81))
print(math.pi)
print(math.ceil(4.1))

from math import sqrt, pi

print(sqrt(16))
print(round(pi, 2))

import random as rnd
from math import factorial as fact

rnd.seed(1)
print(rnd.randint(1, 6))
print(fact(5))
print(fact(10))

import math

names = [name for name in dir(math) if not name.startswith("_")]
print(len(names) > 50)
print(names[:8])

import math

print(math.sqrt(144))
print(round(math.pi, 3))

from math import ceil, floor

print(ceil(7.2))
print(floor(7.8))

import math as m

area = m.pi * 15 ** 2
print(f"pizza size: {area:.2f} sm2")

import math
from math import sqrt

print(math.sqrt(49))
print(sqrt(49))

from math import factorial as fact

print("Ways:", fact(6))

import math

pupils = 130
seats = 45
print("Buses:", math.ceil(pupils / seats))
print("Ordinary division:", round (pupils / seats, 2))

import math

print(math.gcd(18, 24))  # найбільший спільний дільник
print(math.lcm(4, 6))  # найменше спільне кратне
print(math.prod([2, 3, 4]))  # добуток усіх чисел списку
print(math.hypot(3, 4))   # гіпотенуза (теорема Піфагора)

import math

a, b = 18, 24
d = math.gcd(a, b)
print(f"{a}/{b} = {a // d}/{b // d}")

import math 

total = 0.1 + 0.2
print(total == 0.3)
print(math.isclose(total, 0.3))
















