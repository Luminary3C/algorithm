from typing import List


class Solution:
    def fourSumCount(self, nums1: List[int], nums2: List[int], nums3: List[int], nums4: List[int]) -> int:
        sum1= {}
        n = len(nums1)
        res = 0
        for i in range(0, n):
            for j in range(0, n):
                num = nums1[i]+nums2[j]
                sum1[num] = sum1.get(num, 0) + 1

        for i in range(0, n):
            for j in range(0, n):
                num = nums3[i]+nums4[j]
                if -num in sum1:
                    res +=1
        return res

if __name__=="__main__":
    nums1 = [1, 2]
    nums2 = [-2, -1]
    nums3 = [-1, 2]
    nums4 = [0, 2]
    test = Solution()
    res = test.fourSumCount(nums1, nums2, nums3, nums4)
    print(res)

