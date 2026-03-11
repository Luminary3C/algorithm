from typing import List
#三次反转，不使用额外空间
class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        n = len(nums)
        k = k%n
        endlist = nums[n-k:]
        beginlist = nums[:n-k]
        for i in range(0, n-k):
            nums[i+k] = beginlist[i]
        for i in range(0, k):
            nums[i] = endlist[i]

if __name__=="__main__":
    nums = [1, 2, 3, 4, 5, 6, 7]
    test = Solution()
    res = test.rotate(nums, 3)
