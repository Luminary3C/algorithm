from typing import List
#四边界法（定义上下左右四个边界）
class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        if not matrix or not matrix[0]: return []

        # 定义四个边界
        upper, lower = 0, len(matrix) - 1
        left, right = 0, len(matrix[0]) - 1
        res = []

        while True:
            # 1. 从左向右走 (上边界)
            for i in range(left, right + 1):
                res.append(matrix[upper][i])
            upper += 1  # 走完这一行，上边界下移
            if upper > lower: break

            # 2. 从上向下走 (右边界)
            for i in range(upper, lower + 1):
                res.append(matrix[i][right])
            right -= 1  # 走完这一列，右边界左移
            if left > right: break

            # 3. 从右向左走 (下边界)
            for i in range(right, left - 1, -1):
                res.append(matrix[lower][i])
            lower -= 1  # 走完这一行，下边界上移
            if upper > lower: break

            # 4. 从下向上走 (左边界)
            for i in range(lower, upper - 1, -1):
                res.append(matrix[i][left])
            left += 1  # 走完这一列，左边界右移
            if left > right: break

        return res

if __name__=="__main__":
    matrix = [[1,2,3,4],[5,6,7,8],[9,10,11,12],[13,14,15,16]]
    test =  Solution()
    res = test.spiralOrder(matrix)
    print(res)
