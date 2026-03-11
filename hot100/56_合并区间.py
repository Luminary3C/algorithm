from typing import List
#先将左端点排序，使得无需更新当前合并区间的左端点，只要遍历更新右端点
class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        res = []
        intervals.sort(key = lambda x:x[0])
        for i in intervals:
            if i[0] <= res[-1][1]:#元素起点比当前合并区间的中点小，则合并
                res[-1][1] = max(i[1], res[-1][1])
            else:
                res.append(i)
        return res


