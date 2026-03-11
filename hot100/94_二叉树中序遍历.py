from collections import deque
from typing import Optional, List


class TreeNode:
    def __init__(self, val = 0, left = None, right = None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        ans = []
        def dfs(node: Optional[TreeNode]):
            if node == None:
                return
            dfs(node.left)
            ans.append(node.val)
            dfs(node.right)
        dfs(root)
        return ans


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


if __name__ == "__main__":
    # 输入层序遍历数组
    input_list = [1, None, 2, 3]

    # 1. 转换：List -> TreeNode
    root_node = build_tree(input_list)

    # 2. 计算：执行中序遍历
    test = Solution()
    result = test.inorderTraversal(root_node)

    print(f"输入数组: {input_list}")
    print(f"中序遍历结果: {result}")

