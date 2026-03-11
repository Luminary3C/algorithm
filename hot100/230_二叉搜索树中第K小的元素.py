from typing import Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        res = []
        def inorder(root, k):
            if root is None:
                return
            inorder(root.left, k)
            res.append(root.val)
            inorder(root.right, k)
        inorder(root, k)
        return res[k-1]


