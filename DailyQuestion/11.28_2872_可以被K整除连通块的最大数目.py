from typing import List
#图的DFS
#先保留每个节点的相邻节点
#题目保证有解。能拆分连通图的条件是其中任意一个连通块能被K整除
#DFS求子树的节点值和
class Solution:
    def maxKDivisibleComponents(self, n: int, edges: List[List[int]], values: List[int], k: int) -> int:
        g = [[] for _ in range(n)]
        for x, y in edges:
            g[x].append(y)
            g[y].append(x)

        def dfs(x, farther):
            sum = values[x]
            for i in g[x]:
                if i != farther:
                    sum+=dfs(i, x)
            nonlocal ans
            if sum%k==0:
                ans+=1
            return sum
        ans = 0
        dfs(0, -1)
        return ans




if __name__ == "__main__":
    n = 5
    edges = [[0, 2], [1, 2], [1, 3], [2, 4]]
    values = [1, 8, 1, 4, 4]
    k = 6
    test = Solution()
    res = test.maxKDivisibleComponents(n, edges, values, k)
    print(res)

