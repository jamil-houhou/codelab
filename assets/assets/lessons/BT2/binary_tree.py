class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

def insert(root, value):
    if root is None:
        return Node(value)
    if value < root.value:
        root.left = insert(root.left, value)
    else:
        root.right = insert(root.right, value)
    return root

def in_order(root):
    if root:
        in_order(root.left)
        print(root.value, end=" ")
        in_order(root.right)

def height(root):
    return 0 if root is None else 1 + max(height(root.left), height(root.right))

root = None
for v in [50, 30, 70, 20, 40, 60, 80]:
    root = insert(root, v)

in_order(root)        # prints the values in order
print()
print("Height:", height(root))
