from typing import List
from collections import Counter


#通过计数来比较两个字符串是否为异位词
#长度过大则考虑哈希表

class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        res = []
        begin, end = 0, len(p)-1
        p = sorted(p)
        while end<len(s):
            tmp = s[begin:end+1]
            tmp = sorted(tmp)
            if tmp == p:
                res.append(begin)
            begin+=1
            end+=1
        return res


class Solution2:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        n, m = len(s), len(p)
        if n < m:
            return []

        res = []
        cnt_s = [0] * 26
        cnt_p = [0] * 26

        # 初始化：统计 p 和 s 的第一个窗口
        for i in range(m):
            cnt_p[ord(p[i]) - ord('a')] += 1
            cnt_s[ord(s[i]) - ord('a')] += 1

        if cnt_s == cnt_p:
            res.append(0)

        # 滑动窗口：移出左侧字符，加入右侧字符
        for right in range(m, n):
            left = right - m

            cnt_s[ord(s[left]) - ord('a')] -= 1
            cnt_s[ord(s[right]) - ord('a')] += 1

            if cnt_s == cnt_p:
                res.append(left + 1)

        return res

if __name__=="__main__":
    s = "cbaebabacd"
    p = "abc"
    test = Solution()
    res = test.findAnagrams(s, p)
    print(res)
