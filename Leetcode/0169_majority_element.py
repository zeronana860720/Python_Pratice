from collections import Counter


class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        # 計算每個數字出現的次數
        counts = Counter(nums)

        # 取得出現次數最多的數字
        return counts.most_common(1)[0][0]


s = Solution()
print(s.majorityElement([3, 2, 3]))
print(s.majorityElement([2, 2, 1, 1, 1, 2, 2]))
print(s.majorityElement([1]))