from typing import Optional, List
from collections import deque
#最近公共祖先，称为lca
#递归进行DFS，三种情况：
#左子树更深，返回（左子树深度+1，左子树lca）
#右子树更深，返回（右子树深度+1，右子树lca）
#相同，返回（左子树深度+1，当前节点）

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# 辅助函数：将列表(层序遍历转) 转换为二叉树
def build_tree(nodes: List[Optional[int]]) -> Optional[TreeNode]:
    if not nodes:
        return None
    root = TreeNode(nodes[0])
    queue = deque([root])
    i = 1
    while queue and i < len(nodes):
        node = queue.popleft()
        # 处理左子节点
        if i < len(nodes) and nodes[i] is not None:
            node.left = TreeNode(nodes[i])
            queue.append(node.left)
        i += 1
        # 处理右子节点
        if i < len(nodes) and nodes[i] is not None:
            node.right = TreeNode(nodes[i])
            queue.append(node.right)
        i += 1
    return root

# 辅助函数：将二叉树转回列表（层序遍历），用于查看结果
def tree_to_list(root: Optional[TreeNode]) -> List[int]:
    if not root: return []
    res, queue = [], deque([root])
    while queue:
        node = queue.popleft()
        if node:
            res.append(node.val)
            queue.append(node.left)
            queue.append(node.right)
        else:
            res.append(None)
    # 移除末尾多余的 None
    while res and res[-1] is None:
        res.pop()
    return res

class Solution:
    def subtreeWithAllDeepest(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        def getlca(root: TreeNode):
            if root==None:
                return 0, None
            leftDepth, leftLca = getlca(root.left)
            rightDepth, rightLca = getlca(root.right)
            if leftDepth > rightDepth:
                return leftDepth+1, leftLca
            elif leftDepth < rightDepth:
                return rightDepth+1, rightLca
            #
            return leftDepth+1,root
        ans, node = getlca(root)
        return node
#返回的是所有最深节点的最小公共祖先，力扣进行了层序遍历输出

if __name__=="__main__":
    data = [3, 5, 1, 6, 2, 0, 8, None, None, 7, 4]
    root = build_tree(data)
    sol = Solution()
    result_node = sol.subtreeWithAllDeepest(root)

    print(f"返回节点的根值是: {result_node.val}")
    print(f"该子树的层序遍历结果是: {tree_to_list(result_node)}")


