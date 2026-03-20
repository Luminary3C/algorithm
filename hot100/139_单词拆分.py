from functools import cache
from typing import List

#完全背包
#枚举最后一段的长度，如果在词表中，则表示子问题：剩余前面的字符串，能否。。。
class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        max_len = max(map(len, wordDict))
        words = set(wordDict)

        @cache
        def dfs(i):#把前缀到i的划分为满足条件的串
            if i==0:
                return True
            for j in range(i-1, max(-1, i-max_len-1), -1):
                if s[j:i] in words and dfs(j):
                    return True
            return False

        return dfs(len(s))


