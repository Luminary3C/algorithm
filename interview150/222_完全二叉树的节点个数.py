from typing import Optional
from collections import deque
#朴素的方法是通过层序遍历统计节点
#更加优秀的方法是通过比较左右子树的高度，递归进行判断

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def countNodes(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        ans = 0
        q = deque([root])
        while q:
            ans+=1
            node = q.popleft()
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
        return ans

    def countNodes2(self, root: Optional[TreeNode]) -> int:
        def countNodes(self, root: Optional[TreeNode]) -> int:
            if not root:
                return 0

            # 1. 计算沿着最左侧下去的高度
            left_height = 0
            left_node = root
            while left_node:
                left_height += 1
                left_node = left_node.left

            # 2. 计算沿着最右侧下去的高度
            right_height = 0
            right_node = root
            while right_node:
                right_height += 1
                right_node = right_node.right

            # 3. 如果左右高度相等，说明是满二叉树，直接用公式计算 (2^h - 1)
            if left_height == right_height:
                return 2**left_height - 1  # 1 << h 等价于 2^h

            # 4. 如果不相等，递归计算左右子树节点数并加上根节点 (1)
            return 1 + self.countNodes(root.left) + self.countNodes(root.right)



