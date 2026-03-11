from typing import List
#考虑最多保留多少列
#定义 f[i] 表示每个子序列都以 i 列结尾时，最多保留的列数
#等价于：在所有字符串中，寻找一个相同的最大列索引集合，使得这些列按原顺序排列时，每一行都保持非递减。

class Solution:
    def minDeletionSize(self, strs: List[str]) -> int:
        m = len(strs[0])
        f = [0] * m
        for i in range(m):#关键是遍历结尾
            for j in range(i):
                if f[j] > f[i] and all(s[j] <= s[i] for s in strs):
                    f[i] = f[j]
            f[i] += 1
        return m - max(f)


if __name__=="__main__":
    strs = ["baabab"]
    test =  Solution()
    res = test.minDeletionSize(strs)
    print(res)


