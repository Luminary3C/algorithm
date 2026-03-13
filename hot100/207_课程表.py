from collections import deque
from typing import List
#判断是否存在环路
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        indegree = [0]*numCourses
        adj = [[] for _ in range(numCourses)]
        for i, j in prerequisites:
            adj[j].append(i)
            indegree[i]+=1

        q=deque()
        for i in range(numCourses):
            if indegree[i]==0:
                q.append(i)
        count=0
        while q:
            count+=1
            pre_course = q.popleft()
            for next_course in adj[pre_course]:
                indegree[next_course]-=1
                if indegree[next_course]==0:
                    q.append(next_course)

        return count==numCourses


if __name__=="__main__":
    numCourses = 2
    prerequisites = [[1, 0], [0, 1]]
    test=Solution()
    res = test.canFinish(numCourses, prerequisites)
    print(res)
