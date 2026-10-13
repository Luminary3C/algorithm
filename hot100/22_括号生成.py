from typing import List
#跟踪左右括号使用的数量，要求r<l,l<n

class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        tmp = []
        def func(l, r):
            nonlocal tmp
            if l == n and r == n:
                res.append("".join(tmp))
                return
            if l<n:
                tmp.append("(")
                func(l+1,r)
                tmp.pop()
            if r<l:
                tmp.append(")")
                func(l, r+1)
                tmp.pop()
        func(0,0)
        return res

if __name__=="__main__":
    n = int(input())
    test = Solution()
    res = test.generateParenthesis(n)
    print(res)

