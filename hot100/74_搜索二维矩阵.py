from typing import List
#将二维数组映射为一维数组，通过二分法进行查找

class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m, n = len(matrix), len(matrix[0])
        left, right = 0, m*n-1
        while left <= right:
            mid = (left+right)//2
            tmp = matrix[mid//n][mid%n]
            if tmp==target:
                return True
            elif tmp<target:
                left = mid+1
            else:
                right = mid-1
        return False

if __name__=="__main__":
    target = 3
    matrix = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]
    test = Solution()
    res = test.searchMatrix(matrix, target)
    print(res)


