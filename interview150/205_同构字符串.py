from collections import defaultdict
#通过同时对两个字符串进行遍历，判断是否存在映射，已经映射关系是否一一对应

class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        dic_s = {}
        dic_t = {}

        for ch_s, ch_t in zip(s, t):
            # 1. 如果已存在映射，检查是否与当前字符冲突
            if ch_s in dic_s and dic_s[ch_s] != ch_t:
                return False
            if ch_t in dic_t and dic_t[ch_t] != ch_s:
                return False

            # 2. 如果无冲突，记录映射规则
            dic_s[ch_s] = ch_t
            dic_t[ch_t] = ch_s

        return True
