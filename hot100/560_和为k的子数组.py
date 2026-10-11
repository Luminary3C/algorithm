from typing import List
from collections import defaultdict
#注意，滑动窗口需要保证元素的非负性才能使用
#参考两数之和的思路，j遍历前缀和，看在此之前有多少前缀和满足值为pre[j]-k
#使用哈希表存储

class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        n = len(nums)
        res = 0
        pre = [0 for _ in range(n+1)]
        for i in range(0, n):
            pre[i+1] = pre[i]+nums[i]
        cnt = defaultdict(int)
        for p in pre:
            res+=cnt[p-k]
            cnt[p]+=1
        return res


if __name__ == "__main__":
    nums = [1,1,1]
    k = 2
    test = Solution()
    res = test.subarraySum(nums, k)
    print(res)