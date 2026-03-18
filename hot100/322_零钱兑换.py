from math import inf
from typing import List
#完全背包
#dp表示选择到前i个硬币的最优解

class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        n = len(coins)
        dp = [0] + [inf]*amount
        for i in range(n):
            for j in range(coins[i], amount+1):
                dp[j] = min(dp[j], dp[j-coins[i]]+1)
        ans = dp[amount]
        return ans if ans!=inf else -1