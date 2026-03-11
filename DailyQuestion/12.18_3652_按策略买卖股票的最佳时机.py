from typing import List
#前缀和

class Solution:
    def maxProfit(self, prices: List[int], strategy: List[int], k: int) -> int:
        n = len(prices)
        presum = [0] * (n + 1)
        pricesum = [0]*(n + 1)
        for i in range(1, n+1):
            presum[i] = presum[i-1] + prices[i-1]*strategy[i-1]
            pricesum[i] = pricesum[i-1] + prices[i-1]
        res = presum[n]
        for i in range(k - 1, n):
            leftProfit = presum[i - k + 1]
            rightProfit = presum[n] - presum[i + 1]
            changeProfit = pricesum[i + 1] - pricesum[i - k // 2 + 1]
            res =max(res, leftProfit + changeProfit + rightProfit)

        return res

if __name__=="__main__":
    prices = [4,2,8,10]
    strategy = [-1,0,1,0]
    k = 4
    test = Solution()
    res = test.maxProfit(prices, strategy, k)
    print(res)



