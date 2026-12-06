import time

for i in range(3, 0, -1):
    print(i)
    time.sleep(0.3)
print("Start!")

import time

start = time.perf_counter()
time.sleep(0.2)
elapsed = time.perf_counter() - start
print("Was there a pause?", elapsed >= 0.2)

import time

start = time.perf_counter()
total = 0
for n in range(1_000_000):
    total += n
elapsed = time.perf_counter() - start
print("Sum:", total)
print(f"Time: {elapsed:.3f} c")

import os

path = os.path.join("school", "10-A", "magazine.txt")
print(path)
print(os.path.basename(path))
print(os.path.dirname(path))

import os

name, ext = os.path.splitext("song.mp3")
print(name)
print(ext)
print(os.path.splitext("photo.final.jpg"))

import os

os.makedirs("photos/2026", exist_ok=True)
with open("photos/note.txt", "w", encoding="utf-8") as f:
    f.write("Photo from the hike")
print(os.path.exists("photos"))
print(os.path.isdir("photos/2026"))
print(os.path.isfile("photos/note.txt"))
print(sorted(os.listdir("photos")))

import os

with open("draft.txt", "w", encoding="utf-8") as f:
    f.write("draft")
os.rename("draft.txt", "final.txt")
print(os.listdir())
os.remove("final.txt")
print(os.listdir())

import os

token = os.environ.get("BOT_TOKEN", "not specified")
print("Token:", token)

import time

for i in range(5, 0, -1):
    print(i)
    time.sleep(0.1)
print("Starting!")

import os

print(os.path.join("school", "10-A", "journal.txt"))

import os

files = ["cat.jpg", "notes.txt", "dog.jpg", "song.mp3"]
for name in files:
    if os.path.splitext(name)[1] == ".jpg":
        print(name)

import os 

os.makedirs("homework/math", exist_ok=True)
os.makedirs("homework/history", exist_ok=True)
print(sorted(os.listdir("homework")))

import os

city = os.environ.get("CITY", "Kyiv")
print("Weather for the city", city)

import time

for ch in "Hello":
    print(ch, end="", flush=True)
    time.sleep(0.05)
print()
    





