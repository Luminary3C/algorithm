#完全背包问题
#平方数值看作体积，价值都为1，求min
from math import inf, isqrt


def dfs(i, j):#表示前i个数可以选择（可以重复），i*i和为j
    if i == 0 :
        return inf if j else 0
    if i*i>j:
        return dfs(i-1, j)
    return min(dfs(i-1, j), dfs(i, j-i*i)+1)

#利用一维数组dp优化
N=10000
dp = [0] + [inf]*N#保留只选择前i个物品的最优解
for i in range(1, isqrt(N)+1):#可以选择前i个
    for j in range(i*i, N+1):#跳过背包容积小于当前物品重量的情况
        dp[j] = min(dp[j], dp[j-i*i]+1)


if __name__ =="__main__":
    n = 12
    res = dfs(isqrt(n), n)
    print((res))