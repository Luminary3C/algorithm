from typing import List
#维护一个n长度的数组，对应索引i表示引用数量为i的论文数量，
#最后从后往前遍历，累加表示当前大于等于当前索引引用的论文数量

class Solution:
    def hIndex(self, citations: List[int]) -> int:
        n = len(citations)
        count = [0]*(n+1)
        for c in citations:
            if c <= n:
                count[c]+=1
            else:
                count[n]+=1
        h = 0
        for i in range(n, -1, -1):
            h+=count[i]
            if h>=i:
                return i
