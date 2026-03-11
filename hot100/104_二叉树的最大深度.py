from typing import Optional, List
from collections import deque


class TreeNode:
    def __init__(self, val=0, left = None, right = None):
        self.val = val
        self.left = left
        self.right = right


def createTree(data: List[Optional[int]])-> Optional[TreeNode]:
    if not data:
        return
    root = TreeNode(data[0])
    q = deque([root])
    i = 1
    while i<len(data) and q:
        tmp = q.popleft()
        if i<len(data) and data[i] is not None:
            tmp.left = TreeNode(data[i])
            q.append(tmp.left)
        i+=1
        if i<len(data) and data[i] is not None:
            tmp.right = TreeNode(data[i])
            q.append(tmp.right)
        i+=1
    return root

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0
        ldepth = self.maxDepth(root.left)
        rdepth = self.maxDepth(root.right)
        return max(ldepth, rdepth)+1

if __name__=="__main__":
    nums = [3, 9, 20, None, None, 15, 7]
    root = createTree(nums)
    test = Solution()
    res = test.maxDepth(root)
    print(res)
