#枚举i，问题变为：nums[j]+nums[k] = nums[i]
#避免重复的方式：外层循环要跳过连续相同的元素，内层同理
class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        res = []
        nums.sort()
        n = len(nums)
        for i in range(n):
            if nums[i]>0:
                break
            if i>0 and nums[i]==nums[i-1]:
                continue
            l, r = i+1, n-1
            while l<r:
                s = nums[i]+nums[l]+nums[r]
                if s<0:
                    l+=1
                elif s>0:
                    r-=1
                else:
                    res.append([nums[i], nums[l], nums[r]])
                    while l<r and nums[l]==nums[l+1]:
                        l+=1
                    while l<r and nums[r]==nums[r-1]:
                        r-=1
                    l+=1
                    r-=1
        return res


if __name__=="__main__":
    nums = [-1, 0, 1, 2, -1, -4]
    test = Solution()
    res = test.threeSum(nums)
    print(res)
