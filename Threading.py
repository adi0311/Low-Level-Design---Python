from threading import Thread, Lock
from random import randrange
import time

NUM_LOCKS = 8
locks = [Lock() for _ in range(NUM_LOCKS)]
data = {}

def get_lock(key):
    return locks[key % NUM_LOCKS]

def update(key):
    lock = get_lock(key)
    with lock:
        if key not in data:
            data[key] = 0
        data[key] += 1
        time.sleep(0.1)

threads = []
for _ in range(20):
    k = randrange(1, 100)
    t = Thread(target=update, args=(k,))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("Data size:", len(data))
