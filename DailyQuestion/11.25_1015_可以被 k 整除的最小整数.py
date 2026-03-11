#需要找出可以被 k 整除的、仅包含数字 1 的最 小 正整数 n 的长度
#推导可得余数res_new = (res_old*10+1)%k
#遍历过程不需要n，且res种类不超过k个
# 当出现重复余数，则死循环无结果
def smallestRepunitDivByK(k: int) -> int:
    if k%2 == 0 or k%5 == 0:
        return -1
    len, res = 1,1
    d=set()
    while res%k != 0:
        res=(res*10+1)%k
        len += 1
        if res in d:
            return -1
        d.add(res)
    return len

#数学定理：如果K与10互质（即K不含因子2和5），那么必然存在一个全1数字能被K整除
def smallestRepunitDivByK2(k: int) -> int:
    if k % 2 == 0 or k % 5 == 0:
        return -1

    remainder = 0
    for length in range(1, k + 1):
        remainder = (remainder * 10 + 1) % k
        if remainder == 0:
            return length

    return -1  # 理论上不会执行到这里

if __name__ == "__main__":
    k = 3
    print(smallestRepunitDivByK(k))