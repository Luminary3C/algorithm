from typing import List
#划动窗口，外层循环表示终止位置
#如果当前窗口的值大于等于target了，窗口就要向前移动了

class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        minlen = len(nums)+1
        left = 0
        right = 0
        sum = 0
        while right < len(nums):
            sum += nums[right]
            while sum >= target:
                minlen = min(minlen, right - left + 1)
                sum -= nums[left]
                left += 1
            right += 1

        if minlen == len(nums)+1:
            return 0
        return minlen


if __name__ == "__main__":
    test = Solution()
    target = 7
    nums = [2, 3, 1, 2, 4, 3]
    res = test.minSubArrayLen(target, nums)
    print(res)