from typing import List
#转置+按行翻转

class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        n = len(matrix)
        top, bottom, left, right = 0, n-1, 0, n-1
        for _ in range(n//2):
            for i in range(right-left):
                tmp = matrix[top][left+i]
                matrix[top][left+i] = matrix[bottom-i][left]
                matrix[bottom-i][left] = matrix[bottom][right-i]
                matrix[bottom][right-i] = matrix[top+i][right]
                matrix[top+i][right] = tmp
            top+=1
            bottom-=1
            left+=1
            right-=1

