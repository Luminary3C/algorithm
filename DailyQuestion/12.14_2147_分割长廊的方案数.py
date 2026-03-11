
class Solution:
    def numberOfWays(self, corridor: str) -> int:
        MOD = 10**9 + 7
        countP = corridor.count('S')
        if countP % 2 or countP==0:
            return 0
        res = 0
        numP = 0
        pre_index = 0
        for index, char in enumerate(corridor):
            if char == "S":
                numP+=1
                if numP%2 == 0 and numP!=0:
                    pre_index = index
                elif numP%2 and numP!=1:
                    tmp = index - pre_index
                    if res == 0:
                        res = tmp%MOD
                    else:
                        res = (res*tmp)%MOD
        if res == 0:
            return 1
        return res

if __name__=="__main__":
    corridor = "PPSPSP"
    test = Solution()
    res = test.numberOfWays(corridor)
    print(res)