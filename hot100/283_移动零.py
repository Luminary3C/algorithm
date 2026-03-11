from typing import List


class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        n = len(nums)
        slow = 0

        for fast in range(n):
            # 只要快指针发现了一个非零元素
            if nums[fast] != 0:
                # 交换 fast 和 slow 指向的元素
                nums[fast], nums[slow] = nums[slow], nums[fast]
                # slow 只有在发生交换后才移动
                slow += 1
        print(nums)
if  __name__=="__main__":
    nums = [1,2,0,3,12]
    test = Solution()
    res = test.moveZeroes(nums)




