from typing import List, Optional


#前序：根左右
#中序：左根右
#后续：左右根
#根据后序遍历的性质，当前区间的末尾元素，必定是当前子树的根节点
#末尾的左侧第一个节点一定是右子树的根节点
#左子树的根节点需要根据中序获得的左子树节点数量来获得
#哈希表存储中序的key:index加速查找
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def buildTree(self, inorder: List[int], postorder: List[int]) -> Optional[TreeNode]:
        tree_hash = { val:index for index, val in enumerate(inorder)}

        def helper(in_left, in_right, post_left, post_right):
            if in_left>in_right or post_left>post_right:
                return None
            root_val = postorder[post_right]
            root = TreeNode(root_val)

            root_idx = tree_hash[root_val]
            left_num = root_idx-in_left

            #递归构造左右子树
            root.left = helper(in_left, root_idx-1, post_left, post_left+left_num-1)
            #root.left = TreeNode(post_left+left_num)

            root.right = helper(root_idx+1, in_right, post_left+left_num, post_right-1)
            #root.right = TreeNode(post_right-1)

            return root

        return helper(0, len(inorder)-1, 0, len(postorder)-1)



