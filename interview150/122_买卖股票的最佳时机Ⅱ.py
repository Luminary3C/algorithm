from typing import List
#只要后一天比前一天上涨，就卖出，不需要找到最大的利润区间
#dp练习：定义dp[i][0]：第 i 天结束时，不持有股票的最大利润
#dp[i][1]：第 i 天结束时，持有股票的最大利润
#两种状态转移：dp[i][0]=max(dp[i-1][0], dp[i-1][1]+price[i])
#dp[i][1]=max(dp[i-1][1], dp[i-1][0]-price[i])
#最终返回dp[n-1][0]
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        dp = [[0]*2 for _ in range(n)]
        dp[0][1] = -prices[0]

        for i in range(1, n):
            dp[i][0] = max(dp[i - 1][0], dp[i - 1][1] + prices[i])
            dp[i][1]=max(dp[i-1][1], dp[i-1][0]-prices[i])
        return dp[n-1][0]