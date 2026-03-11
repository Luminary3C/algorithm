from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        past = {}
        for index, num in enumerate(nums):
            if target - num in past:
                return [index, past[target - num]]
            past[num] = index
        return[]
