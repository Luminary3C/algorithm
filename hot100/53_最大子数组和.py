from typing import List


class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        n = len(nums)
        res = nums[0]
        pre = [0 for _ in range(0, n+1)]
        premin = [0 for _ in range(0, n+1)]
        for i in range(0, n):
            pre[i+1] = pre[i] + nums[i]
            premin[i+1] = min(premin[i], pre[i+1])
        for i in range(0, n):
            res = max(res, pre[i+1] - premin[i])
        return res

class Solution2:
    def maxSubArray(nums: List[int]):
        cur_sum = max_sum = nums[0]
        for x in nums[1:]:
            # 核心逻辑：维护当前元素结尾的最大值
            cur_sum = max(x, cur_sum + x)
            # 记录史上最强时刻
            max_sum = max(max_sum, cur_sum)
        return max_sum

if __name__ == "__main__":
    nums = [5,4,-1,7,8]
    test = Solution()
    res = test.maxSubArray(nums)
    print(res)
