class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = list(s.lower())
        n = len(s)
        slow = 0
        for fast in range(n):
            if "a"<=s[fast]<="z" or "0"<=s[fast]<="9":
                s[slow] = s[fast]
                slow+=1
        i = 0
        j = slow-1
        while i < j:
            if s[i]!=s[j]:
                return False
            i+=1
            j-=1
        return True



