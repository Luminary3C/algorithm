from typing import List
from collections import defaultdict

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        res = {}
        for i, num in enumerate(nums):
            if target-num in res:
                return [i, res[target-num]]
            res[num] = i

if __name__ == "__main__":
    nums = [2, 7, 11, 15]
    target = 9
    test = Solution()
    res = test.twoSum(nums, 9)
    print(res)


