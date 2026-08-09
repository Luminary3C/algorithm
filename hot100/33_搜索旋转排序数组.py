from typing import List
# 二分搜索的变体。
# 旋转后数组不再整体有序，但每次二分后，左右两个半区中至少有一个仍然有序。
# 通过 nums[left] <= nums[mid] 判断左半区是否有序：
# - 若成立，左半区有序；
# - 否则，右半区有序。
# 再判断 target 是否落在有序半区的值域范围内：
# - 若在，则继续搜索该半区；
# - 若不在，则搜索另一半。

class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = (left + right) // 2

            # 找到目标
            if nums[mid] == target:
                return mid

            # 左半部分有序
            if nums[left] <= nums[mid]:

                # target 在左侧有序区间
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1

            # 右半部分有序
            else:

                # target 在右侧有序区间
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1

        return -1


