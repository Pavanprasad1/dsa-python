class Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class Queue:
    def __init__(self, value):
        new_node = Node(value)
        self.first = new_node
        self.last = new_node
        self.length = 1

    def dequeue(self):
        if self.length == 0:
            return None
        temp = self.first
        if self.length == 1:
            self.first = None
            self.last = None
        else:
            self.first = self.first.next
            temp.next = None
        self.length -= 1
        return temp

    def print_queue(self):
        temp = self.first
        while temp is not None:
            print(temp.value)
            temp = temp.next

    def enqueue(self, value):
        new_node = Node(value)
        if self.first is None:
            self.first = new_node
            self.last = new_node
        else:
            self.last.next = new_node
            self.last = new_node
        self.length += 1
        return True


my_queue = Queue(1)
my_queue.enqueue(2)
my_queue.enqueue(3)

print('Before dequeue():')
my_queue.print_queue()

removed = my_queue.dequeue()

print('\nDequeued node:', removed.value)
print('Dequeued node next:', removed.next)

print('\nAfter dequeue():')
my_queue.print_queue()
print('First:', my_queue.first.value)
print('Last:', my_queue.last.value)
print('Length:', my_queue.length)

one_node = Queue(5)

print('\nDequeue the only node:', one_node.dequeue().value)
print('First:', one_node.first)
print('Last:', one_node.last)
print('Dequeue from an empty queue:', one_node.dequeue())
print('Length:', one_node.length)


"""
    EXPECTED OUTPUT:
    ----------------
    Before dequeue():
    1
    2
    3

    Dequeued node: 1
    Dequeued node next: None

    After dequeue():
    2
    3
    First: 2
    Last: 3
    Length: 2

    Dequeue the only node: 5
    First: None
    Last: None
    Dequeue from an empty queue: None
    Length: 0

"""
