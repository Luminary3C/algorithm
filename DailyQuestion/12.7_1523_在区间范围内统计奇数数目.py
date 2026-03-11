#类似于前缀和
#[low,high] 中的正奇数个数，等于 [1,high] 中的正奇数个数，减去 [1,low−1] 中的正奇数个数。
#向下取整求得奇数个数相减

class Solution:
    def countOdds(self, low: int, high: int) -> int:
        if low == high:
            if low%2:
                return 1
            return 0
        begin, end = low, high
        if low%2 == 0: #为偶数
            begin = low + 1
        if high%2 == 1:#为奇数
            end =  high + 1

        return  (end - begin + 1)//2

    def countOdds2(self, low: int, high: int) -> int:
        return (high+1)//2 - low//2