from typing import List


class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        n = len(nums)
        slow, fast = 0, 1
        for fast in range(n):
            if nums[fast]!=0:
                nums[slow], nums[fast] = nums[fast], nums[slow]
                slow+=1

        print(nums)


if  __name__=="__main__":
    nums = [1,2,0,3,12]
    test = Solution()
    res = test.moveZeroes(nums)
    print(res)




