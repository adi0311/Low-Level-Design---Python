from sortedcontainers import SortedList

class Node:
    def __init__(self, value: int, prev=None, next=None):
        self.value = value
        self.prev = prev
        self.next = next

class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
    
    def add_value(self, value: int) -> Node:
        node = Node(value)
        if self.tail:
            self.tail.next = node
            node.prev = self.tail
            self.tail = node
        else:
            self.head = self.tail = node
        return node
    
    def remove_node(self, node: Node):
        if node.prev:
            node.prev.next = node.next
        else:
            self.head = node.next
        if node.next:
            node.next.prev = node.prev
        else:
            self.tail = node.prev

class MaxStack:
    def __init__(self):
        self.dll = DoublyLinkedList()
        self.sl = SortedList()
    
    def push(self, value: int) -> None:
        new_node = self.dll.add_value(value)
        self.sl.add((value, id(new_node), new_node))

    def pop(self) -> int:
        tail = self.dll.tail
        if tail:
            self.sl.remove((tail.value, id(tail), tail))
            self.dll.remove_node(tail)
            return tail.value
        return -1

    def top(self) -> int:
        tail = self.dll.tail
        if tail:
            return tail.value
        return -1

    def peekMax(self) -> int:
        if len(self.sl) > 0:
            return self.sl[-1][0]
        return -1

    def popMax(self) -> int:
        if len(self.sl) > 0:
            value, _, node = self.sl.pop(-1)
            self.dll.remove_node(node)
            return value
        return -1

ms = MaxStack()
ms.push(1)
ms.push(2)
ms.push(5)
ms.push(8)
ms.push(6)
ms.push(5)
ms.push(7)
print(ms.peekMax())
print(ms.popMax())
print(ms.pop())
print(ms.peekMax())
print(ms.top())
