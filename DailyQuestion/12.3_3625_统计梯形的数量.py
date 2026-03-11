from cmath import inf
from collections import defaultdict
from typing import List
#哈希表两层嵌套存储，斜率-截距-数量，相同斜率且截距不同的线才能组成梯形
#考虑平行四边形重复计算，当两个线段中点相同，则组成平行四边形
#同样哈希表两层嵌套存储，中点-斜率（截距）-数量

#优化：内部优化为列表更轻量

class Solution:
    def countTrapezoids(self, points: List[List[int]]) -> int:
        cnt = defaultdict(lambda: defaultdict(int))  # 斜率 -> 截距 -> 个数
        cnt2 = defaultdict(lambda: defaultdict(int))  # 中点 -> 斜率 -> 个数

        for i, (x, y) in enumerate(points):
            for x2, y2 in points[:i]:
                dy = y - y2
                dx = x - x2
                k = dy / dx if dx else inf
                b = (y * dx - x * dy) / dx if dx else x
                cnt[k][b] += 1  # 按照斜率和截距分组
                cnt2[(x + x2, y + y2)][k] += 1  # 按照中点和斜率分组

        ans = 0
        for m in cnt.values():
            s = 0
            for c in m.values():
                ans += s * c
                s += c

        for m in cnt2.values():
            s = 0
            for c in m.values():
                ans -= s * c  # 平行四边形会统计两次，减去多统计的一次
                s += c

        return ans


if __name__=="__main__":
    points = [[-3,2],[3,0],[2,3],[3,2],[2,-3]]
    test = Solution()
    res = test.countTrapezoids(points)
    print(res)