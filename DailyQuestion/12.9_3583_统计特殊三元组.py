from typing import List
#两张哈希表统计数值的数量，遍历中间的数j
# 一张表示总的值和对应出现的次数，一张表示当前遍历中出现的次数(考虑0出现的情况)

class Solution:
    def specialTriplets(self, nums: List[int]) -> int:
        MOD = 10**9+7
        res = 0
        n = len(nums)
        if n < 3:
            return 0
        for j in range(1, n-1):
            left, right = 0, 0
            for i in range(0, j):
                if nums[i] == 2*nums[j]:
                    left+=1
            for k in range(j+1, n):
                if nums[k] == 2*nums[j]:
                    right+=1
            res = (res+left*right)%MOD

        return res

class Solution2:
    def specialTriplets(self, nums: List[int]) -> int:
        MOD = 10**9+7
        res = 0
        cnt, current_cnt  = {}, {}
        for value in nums:
            if value in cnt:
                cnt[value] += 1
            else:
                cnt[value] = 1

        current_cnt[nums[0]] = 1
        for j in range(1, len(nums)-1):
            num = 2*nums[j]
            if num in current_cnt:
                left_num = current_cnt[num]
                if num == 0:
                    right_num = cnt[num] - current_cnt[num] -1
                else:
                    right_num = cnt[num] - current_cnt[num]
                res = (res+left_num*right_num)%MOD
            if nums[j] in current_cnt:
                current_cnt[nums[j]] += 1
            else:
                current_cnt[nums[j]] = 1
        return res

if __name__=="__main__":
    nums =[0, 1, 0, 0]
    test = Solution2()
    res = test.specialTriplets(nums)
    print(res)
