from functools import cache
from typing import List
#dfs
#动态规划法（困难）

class Solution:#DFS会超时
    def numberOfPaths(self, grid: List[List[int]], k: int) -> int:
        MOD = 10**9 + 7
        m, n = len(grid), len(grid[0])

        @cache
        def dfs(i, j, r):
            num = 0
            if i==m-1 and j==n-1:#遍历结束
                if r==0:
                    return 1
                return 0
            if i+1<m:#向下
                num = (num + dfs(i+1, j, (grid[i+1][j]+r)%k))%MOD
            if j+1<n:
                num = (num + dfs(i, j+1, (grid[i][j+1]+r)%k))%MOD
            return num
        res = dfs(0,0,grid[0][0]%k)
        dfs.cache_clear()
        return res

class Solution2:#DP
    #dp[i][j][r]表示到达(i,j)处对K求余为r的方案数，只能从左侧或上侧转移
    #边界为i=0或j=0，此时dp[i][j][r]=dp[][][r_pre]
    # 否则dp[i][j][r]=dp[i-1][j][r_pre]+dp[i][j-1][r_pre]
    def numberOfPaths(self, grid: List[List[int]], k: int) -> int:
        MOD = 10**9 + 7
        m, n = len(grid), len(grid[0])
        dp = [[[0 for _ in range(k)] for _ in range(m)]for _ in range(n)]
        dp[0][0][grid[0][0]%k]=1
        for i in range(m):
            for j in range(n):
                for r in range(k):
                    n_r = (grid[i][j]+r) % k #加上当前的新余数
                    if i>0:
                        dp[i][j][n_r] = (dp[i-1][j][r]+dp[i][j][n_r])%MOD
                    if j>0:
                        dp[i][j][n_r] = (dp[i][j-1][r] + dp[i][j][n_r]) % MOD
        return dp[m-1][n-1][0]



if __name__ == "__main__":
    grid = [[5,2,4],[3,0,5],[0,7,2]]
    k = 3
    test = Solution2()
    res = test.numberOfPaths(grid, k)
    print(res)