from typing import List

class Solution:
    def canJump(self, nums: List[int]) -> bool:
        max_dist = nums[0]
        end = len(nums)-1

        for index, jump in enumerate(nums):
            if index > max_dist:
                return False

            max_dist = max(max_dist, index+jump)

            if max_dist>= end:
                return True
        return False