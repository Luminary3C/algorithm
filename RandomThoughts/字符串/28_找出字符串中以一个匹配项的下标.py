# 不使用暴力破解，KMP算法实现
# 定义PMT存储字符串的前缀集合与后缀集合的交集中最长元素的长度
# 当某个位置失配时，将模式字符串的指针跳到前一位的PMT值
# 方便变成，将PMT数组向后偏移一位获得next数组，固定next[0]= -1

class Solution:#O(nm)的时间复杂度
    def strStr(self, haystack: str, needle: str) -> int:
        n, m = len(haystack), len(needle)
        for i in range(0, n-m+1):
            if haystack[i:i+m] == needle:
                return i
        return -1

    #KMP算法
    def strStr2(self, haystack: str, needle: str) -> int:
        def getNext(needle:str):
            next = [0] * (len(needle))
            next[0] = -1
            i, j = 0, -1
            while(i < len(needle)-1):#不会走到next[n]，可以舍去
                if j == -1 or needle[i] == needle[j]:
                    i+=1
                    j+=1
                    if needle[i] != needle[j]:
                        next[i] = j
                    else:
                        next[i] = next[j]
                else:
                    j = next[j]
            return next

        i, j = 0, 0
        next = getNext(needle)
        while i < len(haystack) and j < len(needle):
            if j == -1 or haystack[i] == needle[j]:
                i+=1
                j+=1
            else:
                j = next[j]
        if j == len(needle):
            return i-j
        return -1




if __name__=="__main__":
    haystack = "sadbutsad"
    needle = "sad"
    test = Solution()
    res = test.strStr2(haystack, needle)
    print(res)

