from typing import Optional
#枚举每个节点，返回左右子树的最大值之和
#如果为负数，则可以选择返回0（不选）
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        ans = float("-inf")
        def dfs(node):
            if node is None:
                return 0
            lval = dfs(node.left)
            rval = dfs(node.right)
            nonlocal ans
            ans = max(ans, lval+rval+node.val)
            return max(max(lval, rval)+node.val, 0)
        dfs(root)
        return ans
