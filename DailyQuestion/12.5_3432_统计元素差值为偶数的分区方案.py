from typing import List


class Solution:
    def countPartitions(self, nums: List[int]) -> int:
        pre = [0 for _ in range(len(nums)+1)]
        sum = 0
        res = 0
        for i in range(len(nums)):
            pre[i+1] = pre[i]+nums[i]
            sum+=nums[i]
        for i in range(1, len(nums)):
            if (abs(sum-2*pre[i]))%2==0 :
                res+=1
        return res

if __name__=="__main__":
    nums = [2,4,6,8]
    test = Solution()
    res = test.countPartitions(nums)
    print(res)