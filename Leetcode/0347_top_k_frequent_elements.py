from collections import Counter


class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        count_nums = Counter(nums)
        common_list = count_nums.most_common(k)

        # 每個元組是 (數字, 出現次數)，只取數字
        result = []
        for item in common_list:
            result.append(item[0])
        return result


if __name__ == "__main__":
    solution = Solution()
    assert sorted(solution.topKFrequent([1, 1, 1, 2, 2, 3], 2)) == [1, 2]
    assert solution.topKFrequent([1], 1) == [1]
    assert sorted(solution.topKFrequent([5, 5, 5, 5, 8, 8, 3, 3, 3, 2], 3)) == [3, 5, 8]
    assert sorted(solution.topKFrequent([-1, -1, 0, 0, 2], 2)) == [-1, 0]
    print("All 4 tests passed.")
