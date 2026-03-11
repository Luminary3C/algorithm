from typing import Optional
#需要辅助函数，判断左右子树是否对称

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def issame(self, lnode, rnode):
        if lnode is None or rnode is None:
            return lnode is rnode
        return lnode.val==rnode.val and \
            self.issame(lnode.left, rnode.right) and self.issame(lnode.right, rnode.left)


    def isSymmetric(self, root: Optional[TreeNode]) -> bool:
       return self.issame(root.left, root.right)