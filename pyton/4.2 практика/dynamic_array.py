class DynamicArray:
    def __init__(self):
        self.capacity = 4
        self._size = 0
        self._data = [None] * self.capacity
    def __len__(self):
        return self._size
    def __getitem__(self, index):
        if not isinstance(index, int) or isinstance(index, bool):
            raise TypeError("индекс должен быть целым числом")
        if index < 0 or index >= self._size:
            raise IndexError(f"индекс {index} вне диапазона [0, {self._size})")
        return self._data[index]
    def __setitem__(self, index, value):
        if not isinstance(index, int) or isinstance(index, bool):
            raise TypeError("индекс должен быть целым числом")
        if index < 0 or index >= self._size:
            raise IndexError(f"индекс {index} вне диапазона [0, {self._size})")
        self._data[index] = value
    def append(self, item):
        if self._size == self.capacity:
            self._resize(2 * self.capacity)
        self._data[self._size] = item
        self._size += 1
    def _resize(self, new_capacity):
        new_data = [None] * new_capacity
        for i in range(self._size):
            new_data[i] = self._data[i]
        self._data = new_data
        self.capacity = new_capacity
    def pop(self):
        if self._size == 0:
            raise IndexError("pop из пустого массива")
        self._size -= 1
        item = self._data[self._size]
        self._data[self._size] = None
        return item
    def __repr__(self):
        items = ", ".join(repr(self._data[i]) for i in range(self._size))
        return f"DynamicArray([{items}])"
if __name__ == "__main__":
    a = DynamicArray()
    assert a.capacity == 4
    for x in range(5):
        a.append(x * 10)
    assert len(a) == 5
    assert a.capacity == 8
    assert a[4] == 40
    a[1] = 99
    assert a[1] == 99
    assert a.pop() == 40
    assert len(a) == 4
    assert a.capacity == 8
    try:
        a[4]
    except IndexError:
        pass
    else:
        raise AssertionError("ожидался IndexError")
    print(a)
