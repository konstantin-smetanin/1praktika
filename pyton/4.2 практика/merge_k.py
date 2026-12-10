class PriorityQueue:
    def __init__(self):
        self._items = []
    def push(self, priority, item):
        self._items.append((priority, item))
    def pop_min(self):
        if not self._items:
            raise IndexError("pop_min из пустой очереди")
        best = 0
        for i in range(1, len(self._items)):
            if self._items[i] < self._items[best]:
                best = i
        priority, item = self._items.pop(best)
        return item
    def __len__(self):
        return len(self._items)
def merge_k_sorted(lists):
    queue = PriorityQueue()
    for i, lst in enumerate(lists):
        if lst:
            queue.push(lst[0], (i, 0))
    result = []
    while len(queue) > 0:
        i, j = queue.pop_min()
        result.append(lists[i][j])
        if j + 1 < len(lists[i]):
            queue.push(lists[i][j + 1], (i, j + 1))
    return result
if __name__ == "__main__":
    print(merge_k_sorted([[1, 4, 7], [2, 5, 8], [0, 3, 6, 9]]))
    print(merge_k_sorted([[1, 1, 3], [1, 2]]))
    print(merge_k_sorted([[], [1], []]))
    print(merge_k_sorted([]))
    print(merge_k_sorted([[-5, 0, 10], [1]]))
    print(merge_k_sorted([[2], [2], [2]]))
