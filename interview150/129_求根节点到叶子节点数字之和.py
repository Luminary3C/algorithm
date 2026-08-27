from typing import Optional


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def sumNumbers(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        nums = []
        def dfs(node, num):
            num = num*10+node.val
            if node.left == None and node.right == None:
                nums.append(num)
            if node.left:
                dfs(node.left, num)
            if node.right:
                dfs(node.right, num)
        dfs(root, 0)
        return sum(nums)

