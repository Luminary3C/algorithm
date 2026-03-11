from typing import List


class Solution:
    def minDeletionSize(self, strs: List[str]) -> int:
        n = len(strs)
        m = len(strs[0])
        sorted = [False]*n
        ans = 0
        for j in range(m):
            flag = True
            for i in range(1, n):
                if not sorted[i-1] and strs[i-1][j] >strs[i][j]:
                    flag = False
                    ans+=1
                    break
            if flag:
                for i in range(1, n):
                    if strs[i-1][j] < strs[i][j]:
                        sorted[i-1] = True
        return ans

