from cmath import inf
from typing import List
#前缀和

class Solution:
    def maxSubarraySum(self, nums: List[int], k: int) -> int:
        MIN = -1000000000000
        n = len(nums)
        if n < k:
            return MIN

        res = MIN

        for i in range(1, n // k + 1):  # i表示子数组长度是k的多少倍
            current_length = i * k
            if current_length > n:  # 如果当前长度超过数组长度，跳过
                continue

            left = 0
            right = current_length - 1
            current_sum = 0

            # 计算第一个窗口的和
            for j in range(current_length):
                current_sum += nums[j]

            # 滑动窗口
            while right < n:
                res = max(res, current_sum)

                # 移动窗口
                if right + 1 < n:  # 确保不越界
                    current_sum = current_sum - nums[left] + nums[right + 1]
                left += 1
                right += 1

        return res

class Solution2:
    # 前缀和
    #i和j关于K同余则满足条件。对于j的最大区间和，对应前面所有同余位置的最小前缀和
    #遍历前缀和，维护一个数组temp，记录temp[r]表示余数为r的最小前缀和
    def maxSubarraySum(self, nums: List[int], k: int) -> int:
        pre = [0 for _ in range(len(nums)+1)]
        for i in range(len(nums)):
            pre[i+1] = pre[i]+nums[i]
        temp = [inf]*k
        res = -inf
        for index in range(len(pre)):#遍历前缀和
            i= index%k
            res = max(res, pre[index] - temp[i])
            temp[i] = min(temp[i], pre[index])
        return res



if __name__ == "__main__":
    nums = [1,2]
    k = 1
    test = Solution2()
    res = test.maxSubarraySum(nums, k)
    print(res)