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
        cnt_p = Counter(p)  # 统计 p 的每种字母的出现次数
        cnt_s = Counter()  # 统计 s 的长为 len(p) 的子串 t 的每种字母的出现次数
        ans = []

        for right, c in enumerate(s):
            cnt_s[c] += 1  # 右端点字母进入窗口

            left = right - len(p) + 1
            if left < 0:  # 窗口长度不足 len(p)
                continue

            if cnt_s == cnt_p:  # t 和 p 的每种字母的出现次数都相同
                ans.append(left)  # t 左端点下标加入答案

            cnt_s[s[left]] -= 1  # 左端点字母离开窗口

        return ans

if __name__=="__main__":
    s = "cbaebabacd"
    p = "abc"
    test = Solution()
    res = test.findAnagrams(s, p)
    print(res)
