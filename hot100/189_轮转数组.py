from typing import List
#三次反转，不使用额外空间
class Solution:
    # 注：请勿使用切片，会产生额外空间
    def rotate(self, nums: List[int], k: int) -> None:
        def reverse(i: int, j: int) -> None:
            while i < j:
                nums[i], nums[j] = nums[j], nums[i]
                i += 1
                j -= 1

        n = len(nums)
        k %= n  # 轮转 k 次等同于轮转 k % n 次
        reverse(0, n - 1)
        reverse(0, k - 1)
        reverse(k, n - 1)


if __name__=="__main__":
    nums = [1, 2, 3, 4, 5, 6, 7]
    test = Solution()
    res = test.rotate(nums, 3)
