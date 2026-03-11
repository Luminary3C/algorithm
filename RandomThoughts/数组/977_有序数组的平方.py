from typing import List
#除去排序外，双指针法
#最大元素平方一定出现在两边，维护两个指针，依次将剩余最大的平方加入答案

class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        left = 0
        right, pos = len(nums)-1, len(nums)-1
        res = [0]*len(nums)

        while left<=right:
            if(nums[left]*nums[left]>nums[right]*nums[right]):
                res[pos] = nums[left]*nums[left]
                left+=1
                pos-=1
            else:
                res[pos] = nums[right] * nums[right]
                right-=1
                pos -= 1
        return res




if __name__ == "__main__":
    nums = [-4, -1, 0, 3, 10]
    test = Solution()
    res = test.sortedSquares(nums)
    print(res)