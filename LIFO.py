class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

class Stack:
    def __init__(self):
        self.top = None
        self._size = 0

    def push(self, value):
        new_node = Node(value)
        new_node.next = self.top
        self.top = new_node
        self._size += 1

    def pop(self):
        if self.is_empty():
            raise IndexError("Stack is empty")

        value = self.top.value
        self.top = self.top.next
        self._size -= 1
        return value

    def peek(self):
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self.top.value

    def is_empty(self):
        return self.top is None


stak = Stack()

stak.push(1)
stak.push(2)
stak.push(3)

print(stak.peek())
print(stak.pop())
print(stak.peek())
print(stak.is_empty())
print(stak.pop())
print(stak.pop())
print(stak.is_empty())