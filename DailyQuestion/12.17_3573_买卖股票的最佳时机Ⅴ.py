from functools import cache
from typing import List
#定义三个dp状态 dps(i,j,state)分别表示经过i天后，恰好经历j次交易，state有三种状态
#三个状态转移方程，分别针对三种当前的状态：
# dfs(i,j,0)=max(dfs(i−1,j,0),dfs(i−1,j,1)+prices[i],dfs(i−1,j,2)−prices[i])
# dfs(i,j,1)=max(dfs(i−1,j,1),dfs(i−1,j−1,0)−prices[i])
# dfs(i,j,2)=max(dfs(i−1,j,2),dfs(i−1,j−1,1)+prices[i])


class Solution:
    def maximumProfit(self, prices: List[int], k: int) -> int:

        @cache
        def dfs(i, j, state):
            if j == 0:
                return 0
            if i == 0:
                return 0 if state==0 else -prices[0] if state == 1 else prices[0]

            if state == 0:
                return max(dfs(i-1, j, 0), dfs(i-1, j, 1)+prices[i],  dfs(i-1, j, 2)-prices[i])
            elif state == 1:
                return max(dfs(i - 1, j, 1), dfs(i - 1, j - 1, 0) - prices[i])
            else:
                return max(dfs(i - 1, j, 2), dfs(i - 1, j - 1, 0) + prices[i])

        ans = dfs(len(prices)-1, k, 0)
        dfs.cache_clear()
        return ans

if __name__=="__main__":
    prices = [1, 7, 9, 8, 2]
    k = 2
    test = Solution()
    res = test.maximumProfit(prices, k)
    print(res)



