from typing import List
#本质是在数轴上有多个区间，每个区间至少要覆盖添加的一个点，求点最少的数量
#从第一个区间考虑，最贪心的方法就是将点放置在最右侧的端点，尽量可能在后面的区间中，就不必再添加端点了
#因此需要先对右端点进行排序
class Solution:
    def findMinArrowShots(self, points: List[List[int]]) -> int:
        points.sort(key=lambda p : p[1])
        res = 0
        pre = -float("inf")
        for p0, p1 in points:
            if pre<p0:
                res+=1
                pre = p1
        return  res

if __name__ == "__main__":
    points = [[10,16],[2,8],[1,6],[7,12]]
    test = Solution()
    res = test.findMinArrowShots(points)
    print(res)