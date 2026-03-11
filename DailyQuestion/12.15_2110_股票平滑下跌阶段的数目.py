from typing import List

class Solution:
    def getDescentPeriods(self, prices: List[int]) -> int:
        res = 0
        pre = 0
        for i in range(1, len(prices)):
            if prices[i] == prices[i-1]-1:
                continue
            else:
                n = i-pre
                res+=(n+1)*n//2
                pre = i
        n_last = len(prices) - pre
        res += (n_last * (n_last + 1)) // 2
        return res

class Solution2:
    def getDescentPeriods(self, prices: List[int]) -> int:
        if not prices:
            return 0
        current_descent_count = 1
        total_descent_periods = 1

        for i in range(1, len(prices)):
            if prices[i] == prices[i - 1] - 1:
                current_descent_count += 1
            else:
                current_descent_count = 1
            total_descent_periods += current_descent_count

        return total_descent_periods

if __name__=="__main__":
    prices = [3,2,1,4]
    test = Solution()
    res = test.getDescentPeriods(prices)
    print(res)

