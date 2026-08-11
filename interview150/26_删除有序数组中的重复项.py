from typing import List


class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        slow, fast = 0, 1
        n = len(nums)
        for fast in range(1, n):
            if nums[fast]!=nums[slow]:
                slow+=1
                nums[slow]=nums[fast]
        return slow+1

nums = [1,1,2]
test = Solution()
res = test.removeDuplicates(nums)
print(res)