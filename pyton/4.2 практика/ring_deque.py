class Deque:
    def __init__(self):
        self.capacity = 4
        self._size = 0
        self._head = 0
        self._data = [None] * self.capacity
    def __len__(self):
        return self._size
    def is_empty(self):
        return self._size == 0
    def _resize(self, new_capacity):
        new_data = [None] * new_capacity
        for i in range(self._size):
            new_data[i] = self._data[(self._head + i) % self.capacity]
        self._data = new_data
        self._head = 0
        self.capacity = new_capacity
    def push_back(self, item):
        if self._size == self.capacity:
            self._resize(2 * self.capacity)
        self._data[(self._head + self._size) % self.capacity] = item
        self._size += 1

    def push_front(self, item):
        if self._size == self.capacity:
            self._resize(2 * self.capacity)
        self._head = (self._head - 1) % self.capacity
        self._data[self._head] = item
        self._size += 1
    def pop_front(self):
        if self._size == 0:
            raise IndexError("pop_front из пустого дека")
        item = self._data[self._head]
        self._data[self._head] = None
        self._head = (self._head + 1) % self.capacity
        self._size -= 1
        return item
    def pop_back(self):
        if self._size == 0:
            raise IndexError("pop_back из пустого дека")
        index = (self._head + self._size - 1) % self.capacity
        item = self._data[index]
        self._data[index] = None
        self._size -= 1
        return item
    def front(self):
        if self._size == 0:
            raise IndexError("front из пустого дека")
        return self._data[self._head]
    def back(self):
        if self._size == 0:
            raise IndexError("back из пустого дека")
        return self._data[(self._head + self._size - 1) % self.capacity]
    def __repr__(self):
        items = ", ".join(repr(self._data[(self._head + i) % self.capacity]) for i in range(self._size))
        return f"Deque([{items}])"
if __name__ == "__main__":
    d = Deque()
    d.push_back(1)
    d.push_back(2)
    d.push_front(0)
    print(d)
    print(d.pop_back())
    print(d.pop_front())
    print(d)
    for x in range(10):
        d.push_back(x)
    print(d, "capacity:", d.capacity)
    while not d.is_empty():
        d.pop_back()
    try:
        d.pop_front()
    except IndexError as e:
        print(e)
    d.push_front(7)
    d.push_front(6)
    print(d)
