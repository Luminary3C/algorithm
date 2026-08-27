from typing import Optional
#栈模拟中序遍历的过程，需要将根节点及左侧所有的节点压入栈

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class BSTIterator:

    def __init__(self, root: Optional[TreeNode]):
        self.stack = []
        # 初始化：将根节点及其所有左子节点压入栈中
        self._push_all_left(root)

    def _push_all_left(self, node: Optional[TreeNode]):
        """辅助函数：一路向左，将沿途节点全部入栈"""
        while node:
            self.stack.append(node)
            node = node.left

    def next(self) -> int:
        # 1. 栈顶节点即为当前的最小元素
        top_node = self.stack.pop()

        # 2. 如果该节点有右子树，处理右子树（将右子节点及其所有左子节点入栈）
        if top_node.right:
            self._push_all_left(top_node.right)

        # 3. 返回节点值
        return top_node.val

    def hasNext(self) -> bool:
        # 栈不为空，说明还有下一个元素
        return len(self.stack) > 0