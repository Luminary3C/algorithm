from typing import List
#将学号为正数的放在正确的位置上
#注意使用while直至当前位置的数字变得不合法
#本质是通过让元素回到相同的下标位置，然后找出第一个不匹配的下标
#通过交换元素来实现
class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        for i in range(1, len(nums)+2):
            if i not in nums_set:
                return i

    def firstMissingPositive2(self, nums: List[int]) -> int:
        n = len(nums)
        for i in range(n):
            while 0< nums[i] <=n and nums[nums[i]-1] != nums[i]:
                j = nums[i]-1
                nums[i], nums[j] = nums[j], nums[i]

        for i in range(n):
            if i+1!= nums[i]:
                return i+1
        return n+1


if __name__ == "__main__":
    nums = [1,2,0]
    test = Solution()
    res = test.firstMissingPositive(nums)
    print(res)
