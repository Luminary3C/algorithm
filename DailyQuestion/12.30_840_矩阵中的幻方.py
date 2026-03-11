from typing import List
#幻方的中心点一定是5


class Solution:
    def numMagicSquaresInside(self, grid: List[List[int]]) -> int:
        row, cow = len(grid), len(grid[0])
        res = 0
        def isMagic(matrix: List):
            a, b, c, d, e, f, g, h, i = matrix
            matrix.sort()
            for index, num in enumerate(matrix):
                if num != index+1:
                    return False
            if (e==5 and a+b+c==d+e+f==a+d+g==b+e+h==a+e+i==c+e+g==15):
                return True
            return False

        for i in range(row-2):#i, i+2
            for j in range(cow-2):#j, j+2
                list_data = []
                list_data += [grid[r][c] for r in range(i, i + 3) for c in range(j, j + 3)]
                if isMagic(list_data):
                    res+=1
        return res
if __name__=="__main__":
    grid = [[8]]
    test = Solution()
    res = test.numMagicSquaresInside(grid)
    print(res)


