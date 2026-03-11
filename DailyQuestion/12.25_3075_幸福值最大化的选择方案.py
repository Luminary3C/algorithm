from typing import List


class Solution:
    def maximumHappinessSum(self, happiness: List[int], k: int) -> int:
        happiness.sort()
        res = 0
        for i in range(k):
            if happiness[-1-i]-i > 0 :
                res+=happiness[-1-i]-i
            else:
                break
        return res

if __name__=="__main__":
    happiness = [12,1,42]
    k = 3
    test = Solution()
    res = test.maximumHappinessSum(happiness, k)
    print(res)



