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
    
