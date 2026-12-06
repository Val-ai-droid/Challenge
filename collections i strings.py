from collections import Counter

votes = ["Pizza", "Sushi", "Pizza", "Burger", "Pizza", "Sushi"]
c = Counter(votes)
print(c)
print(c["Pizza"])
print(c["Salad"])

from collections import Counter

print(Counter("abrakadabra").most_common(3))
words = Counter("coffee tea coffee juice coffee tea".split())
word, count = words.most_common(1)[0]
print(f"Most popular: {word} ({count} times)")
print("Total words:", words.total())
words.update(["tea", "tea"])
print(words)

from collections import defaultdict

pets = [("cat", "Murchik"), ("dog", "Bobik"), ("cat", "Rudyk")]
groups = defaultdict(list)
for kind, name in pets:
    groups[kind].append(name)
print(dict(groups))

from collections import defaultdict

expenses = [("food", 250), ("transport", 40), ("food",180), ("cinema", 150), ("transport", 40)]
totals = defaultdict(int)
for category, amount in expenses:
    totals[category] += amount 
print(dict(totals))

from collections import defaultdict

students = [("Olga", "10-A"), ("Petro", "10-B"), ("Iryna", "10-A"), ("Maksym", "10-B"), ("Sofiya", "10-C")]
by_class = defaultdict(list)
for name, cls in students:
    by_class[cls].append(name)
for cls, names in by_class.items():
    print(cls, "-", ",".join(names))

from collections import namedtuple

Product = namedtuple("Product", ["name", "price", "qty"])
milk = Product("Milk", 42.5, 2)
print(milk)
print(milk.name, milk.price)
print(milk[0])
print("Due for payment:", milk.price * milk.qty)

from collections import namedtuple

Point = namedtuple("Point", "x y")
p = Point(3, 4)
x, y = p
print(x + y)
p2 = p._replace(x=10)
print(p, p2)
p = 5

import string

print(string.ascii_lowercase)
print(string.digits)
print(string.punctuation)

text ="Hello, world! How are you?"
clean = "".join([ch for ch in text if ch not in string.punctuation])
print(clean)

import random 
import string

random.seed(2026)
chars = string.ascii_letters + string.digits
password = ""
for _ in range(10):
    password += random.choice(chars)
print(password)

from collections import Counter

grades = [10, 8, 10, 12, 8, 10, 9]
grade, times = Counter(grades).most_common(1)[0]
print(f"Most frequent grade: {grade} ({times} times)")

from collections import Counter

print(Counter("kolobok")["o"])

from collections import defaultdict

words = ["apple", "pear", "berry", "pumpkin", "plum"]
groups = defaultdict(list)
for word in words:
    groups[word[0]].append(word)
print(dict(groups))

from collections import namedtuple

City = namedtuple("City", "name population")
cities = [City("Kyiv", 2952000), City("Lviv", 717000), City("Odessa", 1010000)]
biggest = max(cities, key=lambda c: c.population)
print(biggest.name)

import string

text = "Kyiv2026!"
letters = digits = other = 0
for ch in text:
    if ch in string.ascii_letters:
        letters += 1
    elif ch in string.digits:
        digits += 1
    else:
        other += 1
print("Letters:", letters)
print("Digits:", digits)
print("Other:", other)

import string

ABC = string.ascii_lowercase
text = "abc xyz"
result = ""
for ch in text:
    if ch in ABC:
        result += ABC[(ABC.index(ch) + 1) % 26]
    else:
        result += ch
print(result)
