from typing import Optional
#递归需要向上层return结果

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        if not root:
            return False
        def dfs(node, cur_sum):
            cur_sum+=node.val
            if node.left==None and node.right==None:
                return cur_sum==targetSum
            if node.left and dfs(node.left, cur_sum):
                return True
            if node.right and dfs(node.right, cur_sum):
                return True
            return False

        return dfs(root, 0)


