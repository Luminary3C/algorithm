from typing import Optional
#直接采用先序遍历会导致修改right指针的时候丢失右子树
#可以考虑逆先序遍历，先处理右子树，记录上一个处理的子树然后头插法连接

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    head = None
    def flatten(self, root: Optional[TreeNode]) -> None:
        if root is None:
            return
        self.flatten(root.right)
        self.flatten(root.left)
        # 头插法插入节点
        root.left = None
        root.right = self.head
        self.head = root
