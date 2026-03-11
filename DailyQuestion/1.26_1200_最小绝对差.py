from typing import List


class Solution:
    def minimumAbsDifference(self, arr: List[int]) -> List[List[int]]:
        res = []
        minabs = float("inf")
        arr.sort()
        for i in range(len(arr) - 1):
            minabs = min(minabs, arr[i+1]-arr[i])
        for i in range(len(arr) - 1):
            if arr[i+1]-arr[i]==minabs:
                res.append(list((arr[i],arr[i+1])))
        return res



