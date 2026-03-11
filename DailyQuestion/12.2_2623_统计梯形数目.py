from typing import List


class Solution:
    def countTrapezoids(self, points: List[List[int]]) -> int:
        MOD = 1000000000 + 7
        dict1 = dict()
        for index, point in enumerate(points):
            if point[1] not in dict1:
                dict1[point[1]] = 1
            else:
                dict1[point[1]]+=1

        res = 0
        nums = list()
        tmp_sum = 0
        for val1 in dict1.values():
            nums.append(val1)
        for i in range(len(nums)):
            edge = nums[i]*(nums[i]-1)//2
            res = (res+edge*tmp_sum)%MOD
            tmp_sum=(tmp_sum+edge)%MOD

        return res


if __name__=="__main__":
    points = [[1, 0], [2, 0], [3, 0], [2, 2], [3, 2]]
    test = Solution()
    res = test.countTrapezoids(points)
    print(res)