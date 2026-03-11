from collections import Counter


#利用哈希表或者数组先计出总数，右端点从0开始遍历所有情况，先移动，直至无法覆盖字串，
#左端点再次移动，直至无法覆盖字串
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        res = ""
        m, n = len(s), len(t)
        if m<n:
            return res
        cnts, cntt = Counter(), Counter(t)
        ansl, ansr = -1, m
        left, right = 0, 0
        while right<m:
            cnts[s[right]]+=1

            while cnts>= cntt:
                if ansr - ansl > right - left:
                    ansr, ansl = right, left
                cnts[s[left]]-=1
                left+=1
            right += 1
        if ansl == -1:
            return ""
        return s[ansl:ansr+1]
