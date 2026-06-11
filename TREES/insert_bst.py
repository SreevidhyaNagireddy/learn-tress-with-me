class node:
    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None
def insert(root,key):
    if root is None:
        return node(key)
    if key < root.data:
        root.left = insert(root.left,key)
    else:
        root.right = insert(root.right,key)
    return root
def inorder(root):
    if root:
        inorder(root.left)
        print(root.data,end = " ")
        inorder(root.right)
if __name__ == "__main__":
    root = None

    # Insert elements
    keys = [50, 30, 70, 20, 40, 60, 80]

    for k in keys:
        root = insert(root, k)

    print("Inorder Traversal of BST:")
    inorder(root)   