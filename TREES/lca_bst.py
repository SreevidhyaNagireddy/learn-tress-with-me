class TreeNode:
    def __init__(self,data):
        self.data = data
        self.right = None
        self.left = None
def lca(root,p,q):
    if root is None:
        return None
    if root == p or root == q:
        return root
    left = lca(root.left,p,q)
    right = lca(root.right,p,q)
    if left and right:
        return root
    return left if left else right
root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)

p = root.left.left   # Node 4
q = root.left.right  # Node 5

l = lca(root, p, q)
print(l.data) 
        