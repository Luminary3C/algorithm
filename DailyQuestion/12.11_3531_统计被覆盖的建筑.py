from collections import defaultdict
from typing import List
#直接维护每一行的最大最小值
class Solution:
    def countCoveredBuildings(self, n: int, buildings: List[List[int]]) -> int:
        dict_i, dict_j = defaultdict(list), defaultdict(list)
        res = 0
        for item in buildings:
            dict_i[item[0]].append(item[1])
            dict_j[item[1]].append(item[0])
        for item in buildings:
            list_j = dict_i.get(item[0], [])
            list_i = dict_j.get(item[1], [])
            list_j.sort()
            list_i.sort()
            if item[0] > list_i[0] and item[0] < list_i[-1] and item[1] > list_j[0] and item[1] < list_j[-1]:
                res+=1
        return res

class Solution2:
    def countCoveredBuildings(self, n: int, buildings: List[List[int]]) -> int:
        res = 0
        dict_Mini, dict_Maxi, dict_Minj, dict_Maxj = {}, {}, {}, {}
        for item in buildings:
            dict_Mini[item[1]] = min(dict_Mini.get(item[1], n+1), item[0])
            dict_Maxi[item[1]] = max(dict_Maxi.get(item[1], 0), item[0])
            dict_Minj[item[0]] = min(dict_Minj.get(item[0], n+1), item[1])
            dict_Maxj[item[0]] = max(dict_Maxj.get(item[0], 0), item[1])
        for item in buildings:
            mini = dict_Mini.get(item[1], n+1)
            maxi = dict_Maxi.get(item[1], 0)
            minj = dict_Mini.get(item[0], n+1)
            maxj = dict_Maxi.get(item[0], 0)
            if (mini<item[0]<maxi) and (minj<item[1]<maxj):
                res+=1
        return res


if __name__=="__main__":
    n = 3
    buildings = [[1,1],[1,2],[2,1],[2,2]]
    test = Solution()
    res = test.countCoveredBuildings(n, buildings)
    print(res)


