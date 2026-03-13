import sys
from typing import List
#回溯法
#path维护一个当前选择的路径，dfs两个参数，路径长度和剩余可选的节点
#

class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        n = len(nums)
        path = [0]*n
        def dfs(i, s):
            if i == n:
                res.append(list(path))
                return
            for x in s:
                path[i]=x
                dfs(i+1, s-{x})
        dfs(0, set(nums))
        return res
if __name__=="__main__":

    data = list(map(int,sys.stdin.readline().split(",")))
    test = Solution()
    res = test.permute(data)
    print(res)

