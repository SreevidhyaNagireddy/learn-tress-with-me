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

def leaf(root):
    if root is None:
        return 0
   
    if root.left is None and root.right is None:
        return 1
    return leaf(root.left) + leaf(root.right)
print("\n total leaf nodes: ",leaf(Root))
         