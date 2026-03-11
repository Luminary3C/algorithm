from typing import Optional
#直径等于某个节点作为转折的左子树深度加右子树深度的最大值，因此需要遍历所有的节点
#求最大深度时加入全局变量记录每个节点
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        res = 0
        def depth(node):
            nonlocal res
            if node is None:
                return 0
            ldepth = depth(node.left)
            rdepth = depth(node.right)
            res = max(ldepth+rdepth, res)
            return max(ldepth, rdepth)+1
        depth(root)
        return res


