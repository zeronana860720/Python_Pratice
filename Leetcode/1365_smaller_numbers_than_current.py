class Solution:
    def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
        sorted_nums = sorted(nums)

        # 記錄每個數字第一次出現的位置
        first_pos = {}
        for i, n in enumerate(sorted_nums):
            if n not in first_pos:      # 只記第一次
                first_pos[n] = i

        # 用原本的順序，查出每個數字的答案
        result = []
        for n in nums:
            result.append(first_pos[n])
        return result