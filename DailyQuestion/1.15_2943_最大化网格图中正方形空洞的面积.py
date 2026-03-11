from typing import List
#最长连续递增子数组的长度

class Solution:
    def maximizeSquareHoleArea(self, n: int, m: int, hBars: List[int], vBars: List[int]) -> int:
        hBars.sort()
        vBars.sort()

        # 定义一个函数来计算最长连续序列长度，避免重复代码
        def get_max_consecutive(bars):
            if not bars: return 0
            res = 1
            current = 1
            for k in range(1, len(bars)):
                if bars[k] == bars[k - 1] + 1:
                    current += 1
                else:
                    current = 1
                res = max(res, current)
            return res

        hmax = get_max_consecutive(hBars)
        vmax = get_max_consecutive(vBars)

        # 连续 n 个 bar 意味着消除了 n 个小格子的边界，形成了长度为 n+1 的大缺口
        side = min(hmax + 1, vmax + 1)
        return side * side

if __name__ == "__main__":
    n = 2
    m = 1
    hBars = [3, 2, 4]
    vBars = [3, 2]
    test = Solution()
    res = test.maximizeSquareHoleArea(n, m, hBars, vBars)
    print(res)




