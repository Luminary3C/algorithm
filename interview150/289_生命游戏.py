from typing import List
#由于状态更改是统一时刻发生的，因此无法使用BFS来进行，应该同时更改状态，且不使用额外数组来实现
#需要通过增加两个中间状态来记录变化（活细胞变死细胞 -> 标记为 2， 死细胞变活细胞 -> 标记为 3）

class Solution:
    def gameOfLife(self, board: list[list[int]]) -> None:
        """
        不返回任何内容，直接在原数组 board 上进行修改
        """
        m, n = len(board), len(board[0])

        # 8 个相邻方向的偏移量
        directions = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]

        # 步骤 1：遍历每个细胞，根据过去的状态计算，并标记为复合状态
        for r in range(m):
            for c in range(n):
                # 统计当前细胞周围 8 个邻居中“过去”是活的细胞数量
                live_neighbors = 0
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < m and 0 <= nc < n:
                        # 1 和 2 代表过去是活细胞
                        if board[nr][nc] in (1, 2):
                            live_neighbors += 1

                # 规则 1 & 规则 3：活细胞变死细胞 -> 标记为 2
                if board[r][c] == 1:
                    if live_neighbors < 2 or live_neighbors > 3:
                        board[r][c] = 2
                # 规则 4：死细胞变活细胞 -> 标记为 3
                elif board[r][c] == 0:
                    if live_neighbors == 3:
                        board[r][c] = 3

        # 步骤 2：第二次遍历，将复合状态映射为最终的新状态 (0 或 1)
        for r in range(m):
            for c in range(n):
                if board[r][c] == 2:
                    board[r][c] = 0  # 最终死亡
                elif board[r][c] == 3:
                    board[r][c] = 1  # 最终复活

