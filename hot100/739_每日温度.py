from typing import List
# 单调递减栈：
# 栈中维护所有尚未找到“下一个更高温度”的日期下标，
# 且这些下标对应的温度保持单调递减。

class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        res = [0]*n

        stack = []
        for i in range(n):
            while stack and temperatures[i] > temperatures[stack[-1]]:
                pre = stack.pop()
                res[pre] = i-pre
            stack.append(i)
        return res
