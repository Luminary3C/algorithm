from typing import List
#双指针代表的是 可以作为容器边界的所有位置的范围
#每次只有向中间移动移动短板，才可能变大容积
class Solution:
    def maxArea(self, height: List[int]) -> int:
        res = 0
        n = len(height)
        for i in range(0, n):
            for j in range(i+1, n):
                tmp = min(height[i], height[j])*(j-i)
                res = max(res, tmp)
        return res

class Solution2:
    def maxArea(self, height: List[int]) -> int:
        res = 0
        n = len(height)
        left, right = 0, n -1
        while left < right:
            tmp = min(height[left], height[right]) * (right - left)
            res = max(res, tmp)
            if height[left]<height[right]:
                left+=1
            else:
                right-=1
        return res



if __name__=="__main__":
    height = [1,8,6,2,5,4,8,3,7]
    test = Solution2()
    res = test.maxArea(height)
    print(res)

