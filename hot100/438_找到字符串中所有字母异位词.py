from typing import List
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
        if n < m: return []  # 基础边界检查

        res = []
        listp = [0] * 26
        listtmp = [0] * 26

        # 1. 初始化 p 的频率数组
        for c in p:
            listp[ord(c) - 97] += 1

        # 2. 开始滑动窗口
        for i in range(n):
            # 右端点字符进入窗口
            listtmp[ord(s[i]) - 97] += 1

            # 当窗口长度超过 m 时，左端点字符移出窗口
            if i >= m:
                listtmp[ord(s[i - m]) - 97] -= 1

            # 3. 只要当前窗口长度等于 m，就进行比较
            # 这样可以确保最后一个字符也被包含在判断中
            if i >= m - 1:
                if listtmp == listp:
                    res.append(i - m + 1)
        return res

if __name__=="__main__":
    s = "cbaebabacd"
    p = "abc"
    test = Solution2()
    res = test.findAnagrams(s, p)
    print(res)
