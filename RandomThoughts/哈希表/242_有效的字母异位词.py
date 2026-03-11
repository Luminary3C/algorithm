from builtins import str

class Solution:

    def isAnagram(self, s: str, t: str):
        if len(s) != len(t):
            return False
        str_set = {}
        for char in s:
            str_set[char] = str_set.get(char, 0) + 1
        for char in t:
            if str_set.get(char, 0) == 0:
                return False
            str_set[char] = str_set.get(char, 0) - 1
        return True

if __name__=="__main__":
    s = "ab"
    t = "a"
    test = Solution()
    print(test.isAnagram(s, t))