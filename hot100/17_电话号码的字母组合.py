from typing import List
number = ["abc", "def","ghi","jkl","mno","pqrs","tuv","wxyz"]
class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        res = []
        num = list(map(int,digits))
        tmp = []
        def dfs(i):#接收的参数为第几个数字
            nonlocal tmp
            if i == len(digits):
                res.append("".join(tmp))
                return
            for c in number[num[i]-2]:
                tmp+=c
                dfs(i+1)
                tmp.pop()
        dfs(0)
        return res

if __name__=="__main__":
    digits = input()
    test = Solution()
    res = test.letterCombinations(digits)
    print(res)