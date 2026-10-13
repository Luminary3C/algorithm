from typing import List
from collections import deque
#广度优先，关注扩散时间，用队列实现

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        fresh = 0
        ans = 0
        q = deque()
        for i, val1 in enumerate(grid):
            for j, val2 in enumerate(grid[0]):
                if grid[i][j]==1:
                    fresh+=1
                elif grid[i][j]==2:
                    q.append((i, j))

        while q and fresh:
            tmp = q
            q = []
            ans+=1
            for x, y in tmp:
                for i, j in (x-1,y), (x+1,y), (x,y-1),(x,y+1):
                    if 0<=i<m and 0<=j<n and grid[i][j]==1:
                        fresh-=1
                        grid[i][j] =2
                        q.append((i,j))
        return -1 if fresh else ans


