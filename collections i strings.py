from collections import Counter

votes = ["Pizza", "Sushi", "Pizza", "Burger", "Pizza", "Sushi"]
c = Counter(votes)
print(c)
print(c["Pizza"])
print(c["Salad"])


