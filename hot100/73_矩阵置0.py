from typing import List
#朴素的思想是遍历一边矩阵，两个数组分别记录每行每列是否有0存在
#将上面的数组替换为第一行第一列记录，用两个变量记录原来的第一行第一列是否存在0
class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        if not matrix:
            return

        m, n = len(matrix), len(matrix[0])
        first_row_zero = False
        first_col_zero = False

        # 1. 检查第一行是否有 0
        for j in range(n):
            if matrix[0][j] == 0:
                first_row_zero = True
                break

        # 2. 检查第一列是否有 0
        for i in range(m):
            if matrix[i][0] == 0:
                first_col_zero = True
                break

        # 3. 使用第一行和第一列来记录其余部分（从 index 1 开始）的 0 情况
        for i in range(1, m):
            for j in range(1, n):
                if matrix[i][j] == 0:
                    matrix[i][0] = 0  # 标记该行
                    matrix[0][j] = 0  # 标记该列

        # 4. 根据标记，将中间部分置零
        for i in range(1, m):
            for j in range(1, n):
                if matrix[i][0] == 0 or matrix[0][j] == 0:
                    matrix[i][j] = 0

        # 5. 最后单独处理第一行
        if first_row_zero:
            for j in range(n):
                matrix[0][j] = 0

        # 6. 最后单独处理第一列
        if first_col_zero:
            for i in range(m):
                matrix[i][0] = 0
