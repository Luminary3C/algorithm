from typing import List
#回溯，从下标i到n-1，判定选哪一个加入当前队尾
class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        n = len(nums)
        tmp = []
        def dfs(i, n):
            res.append(list(tmp))
            for j in range(i, n):
                tmp.append(nums[j])
                dfs(j+1, n)
                tmp.pop()

        dfs(0, n)
        return res

if __name__=="__main__":
    data = list(map(int, input().split(",")))
    test = Solution()
    res = test.subsets(data)
    print(res)
