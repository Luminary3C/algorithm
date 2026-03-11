from collections import defaultdict
from typing import Optional
#类似于数组中统计有多少个非空连续子数组的元素和恰好等于sum
#DFS遍历，哈希表统计前缀和的出现次数

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> int:
        cnt = defaultdict(int)#字典维护从根开始和为key的个数
        cnt[0] = 1
        ans = 0

        def dfs(node: Optional[TreeNode], s:int):
            if node is None:
                return
            nonlocal ans
            s+=node.val
            ans+=cnt[s-targetSum]
            cnt[s]+=1
            dfs(node.left, s)
            dfs(node.right, s)
            #回溯到祖先，因此状态-1
            cnt[s]-=1

        dfs(root, 0)
        return ans

