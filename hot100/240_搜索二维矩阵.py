from typing import List
#每行二分搜索
#z字形查找，从最右上角开始，每次剔除一行或者一列
class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m, n = len(matrix),len(matrix[0])
        i, j = 0, n-1
        while i<m and j>=0:
            if matrix[i][j]> target:
                j-=1
            elif matrix[i][j]< target:
                i+=1
            else:
                return True
        return False

