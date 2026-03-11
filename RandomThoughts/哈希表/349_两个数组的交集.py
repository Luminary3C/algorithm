from typing import List


class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        res = set()
        temp_set = set()
        for num in nums1:
            temp_set.add(num)
        for num in nums2:
            if num in temp_set:
                res.add(num)
        return list(res)

