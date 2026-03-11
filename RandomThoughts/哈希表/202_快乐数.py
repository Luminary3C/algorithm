
class Solution:
    def isHappy(self, n: int) -> bool:
        record = set()
        while True:
            temp = 0
            while n:
                num = n%10
                temp+=num**2
                n = n//10
            n = temp
            if temp in record:
                return False
            if temp == 1:
                return True
            record.add(temp)

if __name__ == "__main__":
    test = Solution()
    res = test.isHappy(2)
    print(res)
