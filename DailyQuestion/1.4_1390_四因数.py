import math

class Solution:
    def sumFourDivisors(self, nums: list[int]) -> int:
        total_sum = 0

        for num in nums:
            divisors = set()
            # 因子总是成对出现的，只需要遍历到根号 num
            for i in range(1, int(math.sqrt(num)) + 1):
                if num % i == 0:
                    divisors.add(i)
                    divisors.add(num // i)
                    # 如果因子数量已经超过 4 个，直接跳出节省时间
                    if len(divisors) > 4:
                        break

            # 恰好只有 4 个因子时，累加它们的和
            if len(divisors) == 4:
                total_sum += sum(divisors)

        return total_sum

if __name__=="__main__":
    nums = [21, 4, 7]
    test = Solution()
    res = test.sumFourDivisors(nums)
    print(res)


