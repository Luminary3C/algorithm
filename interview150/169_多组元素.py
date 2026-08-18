from typing import List
#朴素的算法是哈希表记录出现的次数
#补充投票算法
class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        dic = {}
        n = len(nums)
        for num in nums:
            dic[num]=dic.get(num, 0)+1
        for num, v in dic.items():
            if v>n//2:
                return num

def majorityElement(nums):
    candidate = None
    count = 0

    for num in nums:
        if count == 0:
            candidate = num

        if num == candidate:
            count += 1
        else:
            count -= 1

    return candidate
