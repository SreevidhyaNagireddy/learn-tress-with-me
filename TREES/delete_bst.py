class node:
    def __init__(self,data):
        self.data = data
        self.right = None
        self.left = None
def insert(root,key):
    if root is None:
        return node(key)
    if key < root.data:
        root.left = insert(root.left,key)
    else:
        root.right = insert(root.right,key)
    return root
def findmin(root):
    while root.left:
        root = root.left
    return root
def delete(root,key):
    if root is None:
        return None
    if key < root.data:
        root.left = delete(root.left,key)
    elif key > root.data:
        root.right = delete(root.right,key)
    else:
        # case 1 no child
        if root.left is None and root.right is None:
            return None
        #case 2 1 child
        elif root.left is None:
            return root.right
        elif root.right is None:
            return root.left
        #case 3 2 child
        temp  = findmin(root.right)
        root.data = temp.data
        root.right = delete(root.right,temp.data)
    return root
def inorder(root):
    if root:
        inorder(root.left)
        print(root.data, end=" ")
        inorder(root.right)

if __name__ == "__main__":
    root = None
    keys = [50, 30, 70, 20, 40, 60, 80]

    for k in keys:
        root = insert(root, k)

    print("Before Deletion:")
    inorder(root)

    # 🔥 Delete node
    root = delete(root, 30)

    print("\nAfter Deleting 50:")
    inorder(root)
        