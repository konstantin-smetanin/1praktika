class Node:
    def __init__(self, data, next=None, prev=None):
        self.data = data
        self.next = next
        self.prev = prev

class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def append(self, data):
        node = Node(data, prev=self.tail)
        if self.head is None:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node
    def prepend(self, data):
        node = Node(data, next=self.head)
        if self.head is None:
            self.tail = node
        else:
            self.head.prev = node
        self.head = node
    def delete(self, data):
        node = self.head
        while node is not None and node.data != data:
            node = node.next
        if node is None:
            return
        if node.prev is None:
            self.head = node.next
        else:
            node.prev.next = node.next
        if node.next is None:
            self.tail = node.prev
        else:
            node.next.prev = node.prev
    def to_list(self):
        values = []
        node = self.head
        while node is not None:
            values.append(node.data)
            node = node.next
        return values
    def to_list_reverse(self):
        values = []
        node = self.tail
        while node is not None:
            values.append(node.data)
            node = node.prev
        return values
if __name__ == "__main__":
    dll = DoublyLinkedList()
    dll.append(1)
    dll.append(2)
    dll.append(3)
    dll.prepend(0)
    assert dll.to_list() == [0, 1, 2, 3]
    assert dll.to_list_reverse() == [3, 2, 1, 0]
    assert dll.head.data == 0
    assert dll.tail.data == 3
    dll.delete(2)
    assert dll.to_list() == [0, 1, 3]
    dll.delete(3)
    assert dll.tail.data == 1
    assert dll.to_list_reverse() == [1, 0]
    dll.delete(999)
    assert dll.to_list() == [0, 1]
    print("итоги проверок:", dll.to_list())
