#看作周期函数，周期为t = 2*rows-2，第一行下表对应t的整数倍k*t，尾行对应（rows-1）+k*t
#每个周期中间行会有两个数字，对应下表为k*t+row(和首尾行计算一致)以及k*t+(t-row)
class Solution:
    def convert(self, s: str, numRows: int) -> str:
        n = len(s)
        if numRows == 1 or numRows >= n:
            return s
        res = []
        t = 2*numRows -2

        for r in range(numRows):
            k = 0
            while r+k*t<n:
                res.append(s[k*t+r])
                if 0<r<numRows-1 and t-r+k*t:
                    res.append(s[t-r+k*t])
                k+=1
        return "".join(res)


