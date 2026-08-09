from typing import List


class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        last_index={}
        for i, ch in enumerate(s):
            last_index[ch] = i
        res = []
        start = 0
        max_index = 0
        for i, ch in enumerate(s):
            max_index = max(max_index, last_index[ch])
            if i == max_index:
                res.append(i-start+1)
                start = i+1
        return res

