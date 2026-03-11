from typing import List


class Solution:
    def reverseString(self, s: List[str]) -> None:
        begin, end = 0, len(s)-1
        while(begin<end):
            tmp = s[begin]
            s[begin] = s[end]
            s[end] = tmp
            begin+=1
            end-=1

if __name__=="__main__":
    s = ["h", "e", "l", "l", "o"]
    test=Solution()
    test.reverseString(s)
    print(s)