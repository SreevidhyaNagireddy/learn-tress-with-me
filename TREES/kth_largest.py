class node:
    def __init__(self,data):
        self.data = data
        self.right = None
        self.left = None
def k_largest(root,k):
    count = 0
    result = None
    def reversed_inorder(node):
        nonlocal count , result
        if not node or result is not None:
            return
        reversed_inorder(node.right)
        count +=1 
        if count == k:
            result = node.data
            return
        reversed_inorder(node.left)
    reversed_inorder(root)
    return result
root = node(5)
root.left = node(3)
root.right = node(7)
root.left.left = node(2)
root.left.right = node(4)
root.right.right = node(8)

print(k_largest(root, 3))