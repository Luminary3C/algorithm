
class Solution:
    def bestClosingTime(self, customers: str) -> int:
        n = len(customers)
        res,index = n, -1
        pre_Y, pre_N = [0 for _ in range(n+1)], [0 for _ in range(n+1)]
        for i in range(0, n):
            if customers[i] == "Y":
                pre_Y[i+1] = pre_Y[i] + 1
                pre_N[i+1] = pre_N[i]
            else:
                pre_Y[i+1] = pre_Y[i]
                pre_N[i+1] = pre_N[i] + 1
        print(pre_Y, pre_N)
        for i in range(0, n+1):
            tmp = pre_N[i] + pre_Y[-1]-pre_Y[i]
            if tmp<res:
                res = tmp
                index = i
        return index

if __name__=="__main__":
    customers = "YYYY"
    test = Solution()
    res = test.bestClosingTime(customers)
    print(res)

