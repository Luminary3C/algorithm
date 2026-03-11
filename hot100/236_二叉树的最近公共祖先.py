#分类讨论，每个节点返回是否找到了q或者p
#遍历整个二叉树：当前节点为空或者为p、q，返回当前节点
#p、q分别在左右子树中，返回当前节点
#p、q都在左或右子树中，返回递归的左或右子树
#左右子树都没有，返回空
class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> TreeNode:
        if root in (None, p, q):
            return root
        left = self.lowestCommonAncestor(root.left, p, q)#左子树返回的值（none,p,q）
        right = self.lowestCommonAncestor(root.right, p, q)#
        if left and right:
            return root

        return left or right



