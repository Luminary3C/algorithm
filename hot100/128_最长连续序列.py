from typing import List
#首先集合去重复
#遍历集合，找到每一个存在的起点(连续序列开头的数字)，循环到末尾
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        res = 0
        tmp = set(nums)
        for x in tmp:
            if x-1 in tmp:
                continue
            y = x+1
            while y in tmp:
                y +=1
            res = max(res, y-x)
        return res



if __name__ == "__main__":
    nums = [100, 4, 200, 1, 3, 2]
    test = Solution()
    res = test.longestConsecutive(nums)
    print(res)
