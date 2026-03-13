from typing import List
#跟踪左右括号使用的数量，要求r<l,l<n

class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        tmp = []
        def func(i, left, right):#已经有几个括号
            nonlocal tmp
            if i==2*n:
                res.append("".join(tmp))
                return
            if left<n:
                tmp.append("(")
                func(i+1, left+1,right)
                tmp.pop()
            if right<left:
                tmp.append(")")
                func(i + 1, left, right+1)
                tmp.pop()
        func(0,0,0)
        return res

if __name__=="__main__":
    n = int(input())
    test = Solution()
    res = test.generateParenthesis(n)
    print(res)

