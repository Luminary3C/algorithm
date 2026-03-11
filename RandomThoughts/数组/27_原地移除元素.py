from typing import List
#双指针法，右指针跳过值为val的元素，修改左指针
class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        left = 0
        for right in range(0,len(nums)):
            if(nums[right]!=val):
                nums[left] =  nums[right]
                left+=1
        return left

if __name__ == "__main__":
    test = Solution()
    nums = [3, 2, 2, 3]
    val = 3
    res = test.removeElement(nums, val)
    print(res)
