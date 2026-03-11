from typing import List


class Solution:
    def minimumBoxes(self, apple: List[int], capacity: List[int]) -> int:
        num = sum(apple)
        res = 0
        capacity.sort()
        for i in range(len(capacity)-1, -1, -1):
            res+=1
            if capacity[i]>=num:
                return res
            num -= capacity[i]


if __name__=="__main__":
    apple = [5, 5, 5]
    capacity = [2, 4, 2, 7]
    test = Solution()
    res = test.minimumBoxes(apple, capacity)
    print(res)