from typing import List


class Solution:
    def getL(self, a: list[int], n: int)->set[int]:
        a.append(1)
        a.append(n)
        a.sort()
        res = set()
        for i in range(0, len(a)):
            for j in range(i+1, len(a)):
                res.add(a[j]-a[i])
        return res

    def maximizeSquareArea(self, m: int, n: int, hFences: List[int], vFences: List[int]) -> int:
        MOD = 10**9 + 7
        seth = self.getL(hFences, m)
        setv = self.getL(vFences, n)
        res = max(seth&setv, default=0)
        return (res*res)%MOD if res else -1

if __name__ == "__main__":
    m = 4
    n = 3
    hFences = [2, 3]
    vFences = [2]
    test = Solution()
    res = test.maximizeSquareArea(m, n, hFences, vFences)
    print(res)





