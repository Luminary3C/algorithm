from typing import List, Optional
from collections import deque
#递归构建平衡二叉树，边界是当数组元素为空，先构建中间节点为根节点
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
#层序遍历构建二叉树
def buildTree(nums:list)->Optional[TreeNode]:
    if nums is None:
        return
    root = TreeNode(nums[0])
    q = deque([root])
    i = 1
    while q and i < len(nums):
        node = q.popleft()
        if i < len(nums) and nums[i] is not None:
            node.left = TreeNode(nums[i])
            q.append(node.left)
        i+=1
        if i < len(nums) and nums[i] is not None:
            node.right = TreeNode(nums[i])
            q.append(node.right)
        i+=1
    return root
def levelOrder(root: Optional[TreeNode]) -> List[List[int]]:
    if root is None:
        return []
    res = []
    p = deque([root])
    while p:
        size = len(p)
        levelres = []
        for _ in range(size):
            node = p.popleft()
            levelres.append(node.val)
            if node.left:
                p.append(node.left)
            if node.right:
                p.append(node.right)
        res.append(levelres)
    return res
class Solution:
    def sortedArrayToBST(self, nums: List[int]) -> Optional[TreeNode]:
        def dfs(left, right):
            if left>right:
                return None
            mid = (left+right)//2
            node = TreeNode(nums[mid])
            node.left = dfs(left, mid-1)
            node.right = dfs(mid+1, right)
            return node
        return dfs(0, len(nums)-1)


if __name__=="__main__":
    nums = [-10, -3, 0, 5, 9]
    test = Solution()
    root1 = test.sortedArrayToBST(nums)
    res = levelOrder(root1)
    print(res)





