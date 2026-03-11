from typing import List

#排序去重复，指针保证去重复
#去重复包括，排序跳过后相邻的两个相同数。同时后两个指针相遇要跳出内层循环
#标准是内层使用while循环，移动两个指针
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        n = len(nums)
        res = []
        if nums[0] > 0:
            return res
        for i in range(0, n-2):
            if i > 0 and nums[i] == nums[i-1]:
                continue
            k = n-1

            for j in range(i+1, k):
                if j > i+1 and nums[j] == nums[j-1]:
                    continue
                while j < k and nums[i] + nums[j] + nums[k]>0:
                    k -= 1
                if j == k:
                    break
                if nums[i] + nums[j] + nums[k] == 0:
                    res.append([nums[i], nums[j], nums[k]])
        return res

if __name__=="__main__":
    nums = [3,-2,1,0]
    test = Solution()
    res = test.threeSum(nums)
    print(res)

