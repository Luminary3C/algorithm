import bisect
from typing import List
#按照结束时间排序，一个数组维护前i个活动中价值最高的哪个活动
#将当前活动i看作是第二个活动，二分查找排序号的最大价值的活动j
class Solution:
    def maxTwoEvents(self, events: List[List[int]]) -> int:
        events.sort(key=lambda x:x[1])
        n = len(events)
        ans = 0
        preMax = [0]*n
        preMax[0] = events[0][2]

        for i in range(1, n):
            preMax[i] = max(preMax[i-1], events[i][2])

        endTime = [e[1] for e in events]
        for i in range(n):
            res = events[i][2]#当前i作为第二个活动，开始时间为events[i][0]
            #搜索所有endTime小于events[i][0]的活动中，返回最大的索引（结束时间最晚）
            index = bisect.bisect_left(endTime, events[i][0]) - 1
            if index>=0:
                res += preMax[index]
            ans = max(res, ans)
        return ans

