
#简单模拟
class Solution:
    def countCollisions(self, directions: str) -> int:
        flag = -1
        res = 0
        for status in directions:
            if status == "L":
                if flag == 0:
                    res += 1
                elif flag > 0:
                    res += flag +1
                    flag = 0
            elif status == "R":
                if flag < 1:
                    flag = 1
                else:
                    flag += 1
            else:
                if flag > 0:
                    res += flag
                flag = 0
        return res

if __name__=="__main__":
    directions = "RLRSLL"
    test = Solution()
    res = test.countCollisions(directions)
    print(res)

