#使用数组实现，维护一个前缀最小值premin
#数组每个为两个元素，分别为（val,premin）
from cmath import inf


class MinStack:

    def __init__(self):
        self.nums = [(0, int(inf))]
    def push(self, val: int) -> None:
        self.nums.append((val, min(val, self.nums[-1][1])))

    def pop(self) -> None:
        self.nums.pop()

    def top(self) -> int:
        return self.nums[-1][0]

    def getMin(self) -> int:
        return self.nums[-1][-1]