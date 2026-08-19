from typing import List
#对每个行/列/九宫格初始化set，遍历时判断是否已经存在

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxs = [set() for _ in range(9)]

        for i in range(9):
            for j in range(9):
                if board[i][j]!=".":
                    if board[i][j] in rows[i] or board[i][j] in cols[j] or board[i][j] in boxs[(i//3)*3+j//3]:
                        return False
                    rows[i].add(board[i][j])
                    cols[j].add(board[i][j])
                    boxs[(i//3)*3+j//3].add(board[i][j])
        return True