from collections import deque
from typing import Optional, List


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def build_tree(data: List[Optional[int]]) -> Optional[TreeNode]:
    """将层序遍历列表转换为 TreeNode 结构"""
    if not data:
        return None

    root = TreeNode(data[0])
    queue = deque([root])
    i = 1
    while queue and i < len(data):
        node = queue.popleft()

        # 处理左子节点
        if i < len(data) and data[i] is not None:
            node.left = TreeNode(data[i])
            queue.append(node.left)
        i += 1

        # 处理右子节点
        if i < len(data) and data[i] is not None:
            node.right = TreeNode(data[i])
            queue.append(node.right)
        i += 1
    return root
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        res = []
        if root is None:
            return res
        q = deque([root])
        while q :
            size = len(q)
            for i in range(size):
                node = q.popleft()
                if i == size-1:
                    res.append(node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
        return res

if __name__=="__main__":
    nums = [1,2,3,4,None,None,None,5]
    root = build_tree(nums)
    test = Solution()
    res = test.rightSideView(root)
    print(res)


