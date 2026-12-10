class Stack:
    def __init__(self):
        self.items = []
    def is_empty(self):
        return len(self.items) == 0
    def push(self,item):
        self.items.append(item)
    def pop(self):
        if self.is_empty():
            raise ValueError("pop")
        return self.items.pop()
    def peek(self):
        if self.is_empty():
            raise ValueError("peek")
        return self.items[-1]
    def size(self):
        return len(self.items)
        
"""
s = Stack()
s.is_empty()
True
s.push(1)
s.push(2)
s.push(3)
s.size()
3
s.peek()
3
s.pop()
3
s.pop()
2
s.is_empty()
False
"""
