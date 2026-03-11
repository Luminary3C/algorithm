from typing import List
#模拟填数
#可以尝试定位四个端点循环进行,考虑奇数边界
class Solution:
    def generateMatrix(self, n: int) -> List[List[int]]:
        res = [[0 for _ in range(n)]for _ in range(n)]
        left, right, up, down = 0, n-1, 0, n-1
        loop = n//2
        count = 1
        for offset in range(1, loop+1):
            for i in range(left, right):
                res[up][i] = count
                count+=1
            for i in range(up, down):
                res[i][right] = count
                count+=1
            for i in range(right, left, -1):
                res[down][i] = count
                count+=1
            for i in range(down, up, -1):
                res[i][left] = count
                count+=1
            left+=1
            right-=1
            up+=1
            down-=1
        if n%2 :
            res[loop][loop] = count
        return res

if __name__ == "__main__":
    test =  Solution()
    res = test.generateMatrix(3)
    print(res)



