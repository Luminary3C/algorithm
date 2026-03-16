import random
from typing import List
#类似于快排思想，每次随机选择一个元素pivot，左边<=pivot，右边大于pivot
#只递归需要的一边

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        n = len(nums)
        target_index = n-k
        left, right = 0, n-1
        while True:
            i = self.partition(nums,left, right)
            if i==target_index:
                return nums[i]
            elif i > target_index:
                right = i-1
            else:
                left = i+1





    def partition(self, nums, left, right):
        i = random.randint(left, right)
        pivot = nums[i]
        nums[i],nums[left] = nums[left],nums[i]
        i, j = left+1, right
        while True:
            while i<=j and nums[i]<pivot:#找到第一个>=pivot的
                i+=1

            while i<=j and nums[j]>pivot:#找到第一个<=pivot的
                j-=1

            if i>=j:
                break

            nums[i], nums[j] = nums[j], nums[i]
            i+=1
            j-=1

        nums[left], nums[j] = nums[j], nums[left]

        return j