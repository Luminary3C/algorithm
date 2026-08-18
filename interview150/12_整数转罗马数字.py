#维护一个映射表以9，5，4，1开头（5，1可以直接一个数字表示，9，4需要表示为减法，其他数字可以加法）
#贪心算法，每次需要减去当前可以减去最大的值（保持为正数）
class Solution:
    def intToRoman(self, num: int) -> str:
        value = [
            (1000, "M"),
            (900, "CM"),
            (500, "D"),
            (400, "CD"),
            (100, "C"),
            (90, "XC"),
            (50, "L"),
            (40, "XL"),
            (10, "X"),
            (9, "IX"),
            (5, "V"),
            (4, "IV"),
            (1, "I")
        ]
        res = []
        for key, val in value:
            while num-key>=0:
                res.append(val)
                num-=key

        return "".join(res)

if __name__=="__main__":
    num = 3749
    test = Solution()
    res = test.intToRoman(num)
    print(res)