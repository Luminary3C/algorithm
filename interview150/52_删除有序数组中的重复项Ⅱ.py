from typing import List
#同Ⅰ，不同之处在于nums[fast]!=nums[slow-2]判断如果把当前 nums[fast] 放进结果，会不会导致某个元素连续出现 3 次

class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        n = len(nums)
        slow = 0
        for fast in range(n):
            if slow<2 or nums[fast]!=nums[slow-2]:
                nums[slow] = nums[fast]
                slow+=1
        return slow
