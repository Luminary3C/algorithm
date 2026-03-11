from typing import List


class Solution:
    def minPairSum(self, nums: List[int]) -> int:
        nums.sort()
        res = 0
        for i in range(len(nums)//2):
            res = max(res, nums[i]+nums[len(nums)-1-i])
        return res

if __name__ == "__main__":
    nums = [3, 5, 2, 3]
    test = Solution()
    res = test.minPairSum(nums)
    print(res)

