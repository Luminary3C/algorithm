from typing import List
#理论最大时间为sum(batteries)//n,作为右边界
#二分法搜索中间位置mid，判断mid是否为可行时间
#判断依据：贪心，当前能提供的总的有效时间为min(batteries[i],mid)求和，大于n*mid则为满足

class Solution:
    def maxRunTime(self, n: int, batteries: List[int]) -> int:
        left, right, ans = 0, sum(batteries)//n, 0
        while left<=right:
            mid = (left+right)//2
            total = 0
            for i in batteries:
                total+=min(i, mid)
            if total>=n*mid:
                ans = mid
                left=mid+1
            else:
                right = mid-1
        return ans

if __name__=="__main__":
    n = 2
    batteries = [1, 1, 1, 1]
    test = Solution()
    res = test.maxRunTime(n, batteries)
    print(res)