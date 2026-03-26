from collections import defaultdict
#遍历字符串添加到字典，当字典中有重复，则删除最左侧的字符
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        res = 0
        cnt = defaultdict(int)
        l = 0
        for i, x in enumerate(s):
            cnt[x]+=1
            while cnt[x]>1:
                cnt[s[l]]-=1
                l+=1
            res = max(res, i-l+1)

        return res
if __name__=="__main__":
    s="abcabcbb"
    test = Solution()
    res = test.lengthOfLongestSubstring(s)
    print(res)

