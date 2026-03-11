from typing import List


class Solution:
    def minTimeToVisitAllPoints(self, points: List[List[int]]) -> int:
        time = 0
        for i in range(1, len(points)):
            x1, y1 = points[i-1]
            x2, y2 = points[i]
            subx, suby = abs(x1-x2), abs(y1-y2)
            time+=max(subx, suby)
        return time

if __name__=="__main__":
    points = [[3,2],[-2,2]]
    test = Solution()
    res = test.minTimeToVisitAllPoints(points)
    print(res)
