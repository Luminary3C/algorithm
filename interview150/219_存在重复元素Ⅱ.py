from typing import List


class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        index_map = {}
        for index, val in enumerate(nums):
            if val in index_map and abs(index_map[val]-index)<=k:
                return True
            index_map[val] = index
        return False



