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



