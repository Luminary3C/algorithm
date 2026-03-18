from typing import List


class Solution:
    def jump(self, nums: List[int]) -> int:
        step = 0
        current = 0
        next = 0
        for i in range(len(nums)-1):
            next = max(next, i+nums[i])
            if i == current:
                current = next
                step+=1
        return step