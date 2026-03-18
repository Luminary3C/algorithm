from typing import List


class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        nums = [[0 for _ in range(numRows)] for _ in range(numRows)]
        for i in range(numRows):
            nums[i][0]=1
            nums[i][i]=1
        res = []
        for i in range(numRows):
            tmp = []
            for j in range(0, i):
                nums[i][j] = nums[i-1][j-1]+ nums[i-1][j]
                tmp.append(nums[i][j])
            tmp.append(nums[i][i])
            res.append(tmp)

        return res

if __name__=="__main__":
    test = Solution()
    res = test.generate(5)
    print(res)




