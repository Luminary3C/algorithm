from typing import List
#前缀和

class Solution:
    def minSubarray(self, nums: List[int], p: int) -> int:
        n = len(nums)
        pre = [0 for _ in range(n+1)]
        for i in range(n):
            pre[i+1] = pre[i]+nums[i]
        ans = n
        sum = pre[-1]%p#求和取模
        hashmap = {}#记录取模余数的下标
        for index, num in enumerate(pre):
            hashmap[num%p] = index
            i = hashmap.get((num-sum)%p, -n)#实际为：(pre[j] % p - sum + p) % p
            ans = min(ans, index-i)
        return ans if ans<n else -1


if __name__=="__main__":
    nums = [3, 1, 4, 2]
    p = 6
    test = Solution()
    res = test.minSubarray(nums, p)
    print(res)

