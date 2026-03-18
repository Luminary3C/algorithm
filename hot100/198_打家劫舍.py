from typing import List
#动态规划，dp表示到第i家最多偷多少
#dp[i] = max(dp[i-1], dp[i-2]+nums[i])

class Solution:
    def rob(self, nums: List[int]) -> int:
        dp = [0 for _ in range(len(nums)+1)]
        dp[1] = nums[0]
        for i in range(2, len(nums)+1):
            dp[i] = max(dp[i-1], dp[i-2]+nums[i-1])
        return dp[len(nums)]

if __name__=="__main__":
    #nums = list(map(int, input()))
    nums = [1,2,3,1]
    test = Solution()
    res = test.rob(nums)
    print(res)
