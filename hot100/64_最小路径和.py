from cmath import inf
from typing import List
#dp[i][j] = min(dp[i-1][j]+nums, dp[i][j-1]+nums)

class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        dp = [[inf for _ in range(n)] for _ in range(m)]
        for i in range(0, m):
            for j in range(0, n):
                if i==0 and j==0:
                    dp[0][0] = grid[0][0]
                else:
                    dp[i][j] = min(dp[i-1][j], dp[i][j-1])+grid[i][j]
        #return dp[m-1][n-1]

        dp = [0 for _ in range(len(grid[0])+1)]
        dp[1] = 0
        for i in range(0, m):
            for j in range(0, n):
                dp[j+1] = min(dp[j], dp[j+1])+grid[i][j]
        return dp[-1]

if __name__ == "__main__":
    grid = [[1,2,3],[4,5,6]]
    test = Solution()
    res = test.minPathSum(grid)
    print(res)
