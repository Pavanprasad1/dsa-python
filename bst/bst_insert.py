class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, value):
        """Add a node holding value in the right spot and return True.

        If value is already in the tree, return False.
        """

        new_node = Node(value)

        if self.root is None:
            self.root = new_node
            return True

        temp = self.root

        while True:

            if new_node.value == temp.value:
                return False

            if new_node.value < temp.value:

                if temp.left is None:
                    temp.left = new_node
                    return True

                temp = temp.left

            else:

                if temp.right is None:
                    temp.right = new_node
                    return True

                temp = temp.right


my_tree = BinarySearchTree()

print("Insert 47:", my_tree.insert(47))

my_tree.insert(21)
my_tree.insert(76)
my_tree.insert(18)
my_tree.insert(27)

print("Root:", my_tree.root.value)
print("Root left:", my_tree.root.left.value)
print("Root right:", my_tree.root.right.value)
print("Root left left:", my_tree.root.left.left.value)
print("Root left right:", my_tree.root.left.right.value)

print("Insert 27 again:", my_tree.insert(27))
