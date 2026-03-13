from typing import List
#遍历每个格子，当第一次遇到未被访问且为1的格子时，答案+1，同时DFS给边上打visited标记
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m, n = len(grid), len(grid[0])
        visited = [[0 for _ in range(n)]for _ in range(m)]
        def dfs(grid, visited, i, j):
            if i < 0 or i>=m or j<0 or j>=n or grid[i][j]=="0" or visited[i][j] ==1:
                return
            visited[i][j]=1
            dfs(grid, visited, i-1, j)
            dfs(grid, visited, i+1, j)
            dfs(grid, visited, i, j-1)
            dfs(grid, visited, i, j+1)
        res = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j]=="1" and visited[i][j]==0:
                    res+=1
                    dfs(grid, visited, i, j)
        return res
class Solution2:
    def numIslands(self, grid: List[List[str]]) -> int:
        m, n = len(grid), len(grid[0])

        def dfs(i: int, j: int) -> None:
            # 出界，或者不是 '1'，就不再往下递归
            if i < 0 or i >= m or j < 0 or j >= n or grid[i][j] != '1':
                return
            grid[i][j] = '2'  # 插旗！避免来回横跳无限递归
            dfs(i, j - 1)  # 往左走
            dfs(i, j + 1)  # 往右走
            dfs(i - 1, j)  # 往上走
            dfs(i + 1, j)  # 往下走

        ans = 0
        for i, row in enumerate(grid):
            for j, c in enumerate(row):
                if c == '1':  # 找到了一个新的岛
                    dfs(i, j)  # 把这个岛插满旗子，这样后面遍历到的 '1' 一定是新的岛
                    ans += 1
        return ans


if __name__=="__main__":
    grid = [
        ['1', '1', '1', '1', '0'],
        ['1', '1', '0', '1', '0'],
        ['1', '1', '0', '0', '0'],
        ['0', '0', '0', '0', '0']
    ]
    test = Solution()
    res = test.numIslands(grid)
    print(res)