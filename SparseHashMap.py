# key -> 1 to 10 ^ 9
# around 100k keys
# high throughput and thread-safe for reads/writes
# pick 10 random integers b/w 1 to 10 ^ 9
# Once 10 values picked, I will spawn 100 concurrent threads.
# Each thread will -> pick random integer from pool, increment by 1 to 50(before applying check if it's present and initialize as 0),
# sleep for random time(0 to 1000ms)

from random import randrange
from threading import Lock, Thread, Condition

class SparseHashMap:
    def __init__(self, max_size: int):
        self.max_size = max_size
        self.hashmap = dict()
        self.lock = set()
    
    def log_capturing(self):
        sleep(randrange(0, 1000))
    
    def perform_operation(self, pool_numbers: list[int]):
        random_pool_number = randrange(0, len(pool_numbers) - 1)
        key_to_increment = pool_numbers[random_pool_number]
        # If we use with lock here, it will lock the hashmap.
        # We want to take lock on per key -> goal
        cv = Condition()
        with cv:
            while key_to_increment in self.lock:
                cv.wait()

        with cv:
            self.lock.add(key_to_increment)
            if key_to_increment not in self.hashmap:
                self.hashmap[key_to_increment] = 0
            random_increment_number = randrange(1, 50)
            self.hashmap[key_to_increment] += random_increment_number
            self.log_capturing()
            self.lock.remove(key_to_increment)
            cv.notify()

def pick_x_random_number(x: int, low: int, high: int):
    numbers = []
    i = 0
    while i < x:
        random_number = randrange(low, high)
        if random_number in numbers:
            continue
        numbers.append(random_number)
        i += 1
    return numbers


sparse_map = SparseHashMap(10 ** 5)
pool_numbers = pick_x_random_number(10, 1, 10 ** 9)

X = 100
threads = []
for i in range(X):
    # Using `args` to pass positional arguments and `kwargs` for keyword arguments
    t = Thread(target=sparse_map.perform_operation, args=(pool_numbers), kwargs={})
    threads.append(t)

# Start each thread
for t in threads:
    t.start()

# Wait for all threads to finish
for t in threads:
    t.join()
