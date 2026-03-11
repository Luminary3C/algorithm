from typing import List
#每次只考虑长度为一的区间
#前缀以及后缀分别维护最高的高度，作为一个区间的左右边

class Solution:
    def trap(self, height: List[int]) -> int:
        res = 0
        n = len(height)
        pre = [0 for _ in range(0, n+1)]
        back = [0 for _ in range(0, n+1)]
        for i in range(0,n):
            pre[i+1] = max(pre[i], height[i])
        for i in range(n-1, -1, -1):
            back[i-1] = max(back[i], height[i])
        for i in range(1, n-1):
            l = max(pre[i], height[i])
            r = max(back[i], height[i])
            res+= min(l, r) - height[i]

        return res

if __name__ == "__main__":
    height = [4,2,0,3,2,5]
    test = Solution()
    res = test.trap(height)
    print(res)

