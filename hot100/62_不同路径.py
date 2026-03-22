#dp[i][j]表示从[0][0]到当前一共有多少条路径
#dp[i][j]=dp[i-1][j]+dp[i][j-1]

class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [[0 for _ in range(n+1)] for _ in range(m+1)]
        dp[1][1]=1
        for i in range(1, m+1):
            for j in range(1, n+1):
                if i == 1 and j == 1:
                    continue
                dp[i][j] = dp[i-1][j] + dp[i][j-1]

        return dp[m][n]

if __name__=="__main__":
    test = Solution()
    res = test.uniquePaths(3,7)
    print(res)
