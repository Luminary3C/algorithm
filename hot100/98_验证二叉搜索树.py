from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        pre = []
        def inOrder(root: Optional[TreeNode])-> Optional[TreeNode]:
            if root is None:
                return
            inOrder(root.left)
            pre.append(root.val)
            inOrder(root.right)
        inOrder(root)
        for i in range(1, len(pre)):
            if pre[i]<=pre[i-1]:
                return False
        return True
