from typing import List, Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        index = {val:i for i, val in enumerate(inorder)}#哈希表存储
        def dfs(prel,prer,inl,inr):#对应前序数组边界及中序数组边界
            #递归终止，
            if prel > prer:
                return None
            #根节点为前序遍历第一个元素
            root_val = preorder[prel]
            root = TreeNode(root_val)
            #中序遍历中下标来确定左子树大小
            in_root_index = index[root_val]
            left_subtree_size = in_root_index - inl

            root.left = dfs(prel + 1, prel + left_subtree_size,
                               inl, in_root_index - 1)

            root.right = dfs(prel + left_subtree_size + 1, prer,
                                in_root_index + 1, inl)

            return root

        n = len(preorder)
        return dfs(0, n - 1, 0, n - 1)




