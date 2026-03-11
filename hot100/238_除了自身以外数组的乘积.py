from typing import List

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = []
        pre = [1 for _ in range(n+1)]
        suf = [1 for _ in range(n+1)]
        for i in range(n):
            pre[i+1] = pre[i]*nums[i]
        for i in range(n-1, 0, -1):
            suf[i-1] = suf[i]*nums[i]
        for i in range(n):
            res.append(pre[i]*suf[i])
        return res

if __name__=="__main__":
    nums = [1, 2, 3, 4]
    test = Solution()
    res = test.productExceptSelf(nums)
    print(res)

