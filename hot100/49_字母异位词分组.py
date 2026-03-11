#将字符串排序后直接对比
from typing import List
from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        record = defaultdict(list)
        for str in strs:
            s = "".join(sorted(str))
            record[s].append(str)
        return list(record.values())







if __name__=="__main__":
    strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
    test = Solution()
    res = test.groupAnagrams(strs)
    print(res)