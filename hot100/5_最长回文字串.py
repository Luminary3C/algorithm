#中心拓展，遍历每一个字符，分别向左向右依次递增一个字符
class Solution:
    def longestPalindrome(self, s: str) -> str:
        ansl, ansr = 0, 0
        n = len(s)
        for i in range(n):
            l= r = i
            while l>=0 and r<n:
                if s[l]==s[r]:
                    if r-l>ansr-ansl:
                        ansl, ansr = l, r
                else:
                    break
                l-=1
                r+=1

        for i in range(n-1):
            if s[i]==s[i+1]:
                l, r = i, i+1
                while l >= 0 and r < n:
                    if s[l] == s[r]:
                        if r - l > ansr - ansl:
                            ansl, ansr = l, r
                    else:
                        break
                    l -= 1
                    r += 1
        return s[ansl:ansr+1]

if __name__=="__main__":
    s = "cbbd"
    test = Solution()
    res = test.longestPalindrome(s)
    print(res)