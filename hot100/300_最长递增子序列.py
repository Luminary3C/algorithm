from bisect import bisect_left
from typing import List
#定义dp[i]为前i个元素中最大子序列的长度
#需要遍历前面所有的j<i，求如果nums[j]<nums[i],max(dp[j]+1)
#dp[i]=max(dp[i]，tmpmax)
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [1]*n
        for i in range(n):
            for j in range(i):
                if nums[j]<nums[i]:
                    dp[i] = max(dp[i], dp[j]+1)
        return max(dp)

#优化为一个贪心问题：
#用一个g数组维护所有长度为j+1的递增子序列中，末尾元素最小的那个

def lengthOfLIS(self, nums: List[int]) -> int:
    g = []
    for num in nums:
        j = bisect_left(g, num)
        if j == len(g):
            g.append(num)
        else:
            g[j] = num
    return len(g)