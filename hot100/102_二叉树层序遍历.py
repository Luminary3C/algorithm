from typing import Optional, List
from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
def buildTree(data: list)->Optional[TreeNode]:
    if data is None:
        return
    root =  TreeNode(data[0])
    p = deque([root])
    i = 1
    while p and i < len(data):
        node = p.popleft()
        if data[i] is not None and i < len(data) :
            node.left = TreeNode(data[i])
            p.append(node.left)
        i+=1
        if data[i] is not None and i < len(data):
            node.right = TreeNode(data[i])
            p.append(node.right)
        i+=1
    return root


class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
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

if __name__=="__main__":
    nums = [3, 9, 20, None, None, 15, 7]
    root = buildTree(nums)
    test = Solution()
    res = test.levelOrder(root)
    print( res)

