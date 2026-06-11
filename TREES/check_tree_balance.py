class node:
    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None
Root = node(10)
Root.left = node(5)
Root.left.left =node(1)
Root.left.right = node(6)
Root.right = node(15)
Root.right.left = node(11)
Root.right.right = node(16)

def display(root,space = 0,level = 5):
    if root is None:
        return 
    space += level
    display(root.right,space)

    print()
    print(" " * (space - level) + str(root.data))

    display(root.left,space)
display(Root)

def height(root):
    if root is None:
        return 0
    if root.left is None and root.right is None:
        return 1
    return 1 + max(height(root.left),height(root.right))
print("\n total height: ",height(Root))

def balance(root):
    if root is None:
        return 0
    left = height(root.left)
    right = height(root.right)

    if abs(right - left) > 1:
        return False
    return balance(root.left) and balance(root.right)
print("\n balance of tree: ",balance(Root))