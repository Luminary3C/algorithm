from math import sqrt

class Solution:
    def countTriples(self, n: int) -> int:
        res = 0
        for a in range(1, n + 1):
            for b in range(1, n + 1):
                c = int(sqrt(a ** 2 + b ** 2 + 1))
                if c <= n and c ** 2 == a ** 2 + b ** 2:
                    res += 1
        return res

#退化为三数求和
class Solution2:
    def countTriples(self, n: int) -> int:
        square = set()
        res = 0
        for i in range(1, n+1):
            square.add(i**2)
        for a in square:
            for b in square:
                c = a + b
                if c in square:
                    res += 1
        return res