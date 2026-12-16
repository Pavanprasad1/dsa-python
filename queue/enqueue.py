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

    def enqueue(self, value):
        new_node = Node(value)
        if self.first is None:
            self.first = new_node
            self.last = new_node
        else:
            self.last.next = new_node
            self.last = new_node
        self.length += 1

    def print_queue(self):
        temp = self.first
        while temp is not None:
            print(temp.value)
            temp = temp.next


my_queue = Queue(1)

print('Before enqueue(2):')
my_queue.print_queue()

my_queue.enqueue(2)

print('\nAfter enqueue(2):')
my_queue.print_queue()
print('First:', my_queue.first.value)
print('Last:', my_queue.last.value)
print('Length:', my_queue.length)

my_queue.first = None
my_queue.last = None
my_queue.length = 0
my_queue.enqueue(4)

print('\nEmpty queue after enqueue(4):')
my_queue.print_queue()
print('First and last are the same node:', my_queue.first is my_queue.last)
print('Length:', my_queue.length)


"""
    EXPECTED OUTPUT:
    ----------------
    Before enqueue(2):
    1

    After enqueue(2):
    1
    2
    First: 1
    Last: 2
    Length: 2

    Empty queue after enqueue(4):
    4
    First and last are the same node: True
    Length: 1

"""
