#二分查找结束时，l 指向第一个大于或等于 target 的位置
class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        def findIndex(l, r):
            if l>r:
                return l
            mid = (l+r)//2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                return findIndex(mid+1, r)
            else:
                return findIndex(l, mid-1)
        findIndex(0, len(nums)-1)