from typing import List
# 二分搜索：最小值位于包含旋转点的区间中
# 使用 nums[left] < nums[mid] 可以判断左半区有序，
# 但需要额外考虑当前搜索区间整体有序的情况
# 使用 nums[mid] > nums[right] 可以判断 mid 位于旋转点左侧，此时最小值一定在 mid 的右侧；
# 否则 mid 位于右侧有序区间，且mid 可能是最小值

#注意本题边界条件不一定符合常规二分搜索的模板，需要根据 mid 是否可能为最小值决定是否保留 mid。

class Solution:
    def findMin(self, nums: List[int]) -> int:
        left, right = 0, len(nums) - 1

        while left < right:
            mid = (left + right) // 2

            if nums[mid] > nums[right]:
                # mid 位于左侧较大的递增区间
                # 最小值一定在 mid 的右侧
                left = mid + 1
            else:
                # mid 位于右侧递增区间
                # 且mid 可能就是最小值，因此保留 mid
                right = mid

        return nums[left]