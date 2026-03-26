from collections import deque
from typing import List
#单调队列（从队首到队尾单调递减）
# 右边入（元素下表进入队尾，同时维护队列单调性，即把前面比他小的出去，严格递减）
# 左边出（元素离开队首）
# 记录/维护答案（根据队首）

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        q = deque()
        res = []
        for index, num in enumerate(nums):
            #维护队尾，更小的出队
            while q and nums[q[-1]]<=num:
                q.pop()
            q.append(index) #存储下标判断队首是否离开
            #维护长度，太长则出去队首
            if q[0]<index-k+1:
                q.popleft()

            if index >= k-1:
                res.append(nums[q[0]])
        return res