import bisect
from typing import List
#循环中要避免重复选取的情况，start记录当前已经选择过的下标

class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        candidates.sort()
        if candidates[0]>target:
            return res
        tmpres = []
        def dfs(start, tmpsum):
            nonlocal tmpres
            if tmpsum==target:
                res.append(list(tmpres))
                return
            for i in range(start, len(candidates)):
                if candidates[i]+tmpsum>target:
                    break
                tmpres.append(candidates[i])
                dfs(i,tmpsum+candidates[i])
                tmpres.pop()
        dfs(0, 0)
        return res
if __name__=="__main__":
    candidates = list(map(int, input().split(" ")))
    target = int(input())
    test = Solution()
    res = test.combinationSum(candidates,target)
    print(res)