class Node:
    def __init__(self, key: int=-1, value: int=-1, prev=None, nex=None):
        self.key = key
        self.value = value
        self.prev = prev
        self.next = nex

class LRUCache:
    def __init__(self, max_size: int):
        self.max_size = max_size
        self.size = 0
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head
        self.mp = dict()
    
    def extract_node(self) -> Node:
        to_be_extracted = self.tail.prev
        before = to_be_extracted.prev
        to_be_extracted.next = None
        to_be_extracted.prev = None
        before.next = self.tail
        self.tail.prev = before
        del self.mp[to_be_extracted.key]
        self.size -= 1
        return to_be_extracted
    
    def extract_particular_node(self, key) -> Node:
        to_be_extracted = self.mp[key]
        before, after = to_be_extracted.prev, to_be_extracted.next
        before.next = after
        after.prev = before
        to_be_extracted.prev = None
        to_be_extracted.next = None
        del self.mp[key]
        self.size -= 1
        return to_be_extracted
    
    def add_to_head(self, key: int, node: Node) -> None:
        first_node = self.head.next
        self.head.next = node
        node.prev = self.head
        node.next = first_node
        first_node.prev = node
        self.mp[key] = node
        self.size += 1

    def put(self, key: int, value: int) -> None:
        if key in self.mp:
            node = self.extract_particular_node(key)
            node.value = value
            self.add_to_head(key, node)
            return

        if self.size == self.max_size:
            self.extract_node()

        new_node = Node(key, value)
        self.add_to_head(key, new_node)

    def get(self, key: int) -> int:
        if key not in self.mp:
            return -1
        extracted_node = self.extract_particular_node(key)
        self.add_to_head(key, extracted_node)
        return extracted_node.value

lru_cache = LRUCache(5)
lru_cache.put(1, 1)
lru_cache.put(2, 2)
lru_cache.put(3, 3)
lru_cache.put(4, 4)
lru_cache.put(5, 5)
lru_cache.put(6, 6)
lru_cache.get(2)
lru_cache.put(1, 1)
print(lru_cache.mp)
