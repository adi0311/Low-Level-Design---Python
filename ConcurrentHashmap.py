from threading import Lock, Thread
class ConcurrentHashMap:
    def __init__(self, key_size: int):
        self.hashmap = dict()
        self.key_size = key_size
        for i in range(1, key_size + 1):
            self.hashmap[i] = 0
        self.lock = Lock()
    
    def update_hashmap(self):
        with self.lock:
            for i in range(1, self.key_size + 1):
                self.hashmap[i] += 1
    
    def __str__(self):
        value = []
        for key in self.hashmap.keys():
            value.append("key: " + str(key) + " and value: " + str(self.hashmap[key]))
        return "\n".join(value)

mp_class = ConcurrentHashMap(100)
X = 10
# trying to put parallel calls here
threads = []
for i in range(X):
    # Using `args` to pass positional arguments and `kwargs` for keyword arguments
    t = Thread(target=mp_class.update_hashmap, args=(), kwargs={})
    threads.append(t)

# Start each thread
for t in threads:
    t.start()

# Wait for all threads to finish
for t in threads:
    t.join()

print(mp_class)
