class Solution:
    def summaryRanges(self, nums: list[int]) -> list[str]:
        res = []
        n = len(nums)
        i = 0
        while i < n:
            start = i
            # 找到连续递增序列的终点
            while i + 1 < n and nums[i + 1] == nums[i] + 1:
                i += 1
            # 根据区间长度格式化输出
            if start == i:
                res.append(str(nums[start]))
            else:
                res.append(f"{nums[start]}->{nums[i]}")
            i += 1  # 开启下一个区间的探索
        return res