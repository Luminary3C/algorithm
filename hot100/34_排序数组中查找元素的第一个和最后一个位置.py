from typing import List
#四种大小情况都可以根据lower_bound进行切换
#本质上需要一个函数，查找第一个>=target的位置，没有则返回数组长度

class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        start = lower_bound(nums, target)
        if start==len(nums) or nums[start]!=target:
            return [-1,-1]
        end = lower_bound(nums, target+1)-1
        return [start, end]


def lower_bound(nums: List[int], target: int) -> int:
        left, right = 0, len(nums) - 1
        while left<=right:#查找第一个>=target的位置,没有则返回数组长度
            mid = (left+right)//2
            if nums[mid]>=target:
                right = mid-1
            else:
                left=mid+1
        return left#left是第一个>=target的位置


