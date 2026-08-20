from typing import List
#先排除左侧完全没有交集的情况，即interval[1]<newinterval[0]的情况
#此时通过interval[0]<=newinterval[0]即可判断是否有交集（因为左侧无交集已经被去除）
#添加右侧无交集的情况

class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        res = []
        i = 0
        n = len(intervals)

        # 阶段 1：在 newInterval 左侧、完全无重叠的区间
        while i < n and intervals[i][1] < newInterval[0]:
            res.append(intervals[i])
            i += 1

        # 阶段 2：与 newInterval 有重叠的区间，进行合并
        while i < n and intervals[i][0] <= newInterval[1]:
            newInterval[0] = min(newInterval[0], intervals[i][0])
            newInterval[1] = max(newInterval[1], intervals[i][1])
            i += 1
        res.append(newInterval)  # 将合并后的完整新区间放入结果

        # 阶段 3：在 newInterval 右侧、完全无重叠的区间
        while i < n:
            res.append(intervals[i])
            i += 1

        return res
