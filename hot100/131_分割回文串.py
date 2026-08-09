#抽象为对于字符串中的所有内部分割，切或者不切
#实际上，对于当前位置，枚举后续分割的字符串所有可能结束的位置，判断这次切割是否为回文串
#到末尾则加入path，否则回溯至上一次分割的位置
from builtins import str
from typing import List


class Solution:
    def partition(self, s: str) -> List[List[str]]:
        def is_pa(sub):
            if sub == sub[::-1]:
                return True
            return False

        res = []
        path = []

        def back(start):
            if start == len(s):
                res.append(path.copy())
            else:
                for end in range(start, len(s)):
                    tmp = s[start:end+1]
                    if not is_pa(tmp):
                        continue
                    path.append(tmp)
                    back(end+1)
                    path.pop()
        back(0)
        return res

if __name__=="__main__":
    test = Solution()
    str = "aab"
    res = test.partition(str)
    print(res)