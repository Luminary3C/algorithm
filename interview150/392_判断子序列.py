#通过一次遍历，nxt[i][c]表示在当前i索引本身及之后的位置中，字母为c 的最近的索引下标，后续检索可以直接访问dp数组
#从而避免了朴素思想中在大量查询下会出现不断遍历不匹配的下标
#nxt[i][c] = i+1 if t[i+1]==c
#           = nxt[i+1][c] if t[i+1]!=c
class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        n = len(t)
        nxt = [[n] * 26 for _ in range(n + 1)]
        for i in range(n - 1, -1, -1):#需要从后往前构建dp
            for c in range(26):
                nxt[i][c] = nxt[i + 1][c]
            nxt[i][ord(t[i]) - ord('a')] = i

        i = -1
        for c in s:
            i = nxt[i + 1][ord(c) - ord('a')]
            if i == n:  # c 不在 t 中，说明 s 不是 t 的子序列
                return False
        return True  # s 是 t 的子序列

