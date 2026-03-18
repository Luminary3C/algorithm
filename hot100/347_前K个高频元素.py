from typing import List
from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap = defaultdict(int)
        for num in nums:
            hashmap[num]+=1
        n = len(nums)
        buckets = [[] for _ in range(n)]
        for key, val in hashmap.items():
            buckets[val].append(key)

        res = []
        for i in range(n, 0, -1):
            for num in buckets[i]:
                res.append(num)
                if len(res)==k:
                    return res





