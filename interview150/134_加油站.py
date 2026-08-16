from typing import List
#如果从某个起点出发，在途中某个位置油量变成负数，那么这个起点到这个位置之间的所有站点，都不可能作为合法起点。

class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        total = 0
        tank = 0
        start = 0

        for i in range(len(gas)):
            diff = gas[i] - cost[i]

            total += diff
            tank += diff

            if tank < 0:
                start = i + 1
                tank = 0

        if total < 0:
            return -1

        return start


