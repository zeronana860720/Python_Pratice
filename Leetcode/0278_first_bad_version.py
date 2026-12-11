# ---- 本機才需要：模擬 LeetCode 內建的 isBadVersion ----
FIRST_BAD = 4   # 假設第 4 版開始壞，可以改成別的數字測試


def isBadVersion(version: int) -> bool:
    return version >= FIRST_BAD

# LeetCode 278. First Bad Version
#
# 【思路】
# 1. 版本是「好好好…壞壞壞」一邊倒，從某一版開始之後全部都壞
# 2. 要找「第一個壞的」，而且要盡量少呼叫 isBadVersion → 用二分搜尋，每次砍一半
# 3. 每次看中間那版：
#    - 壞的 → 第一個壞的在 mid 或它左邊，mid 可能就是答案，要留著 → right = mid
#    - 好的 → 第一個壞的一定在 mid 右邊，mid 不可能是答案 → left = mid + 1
# 4. 範圍縮到只剩一個（left == right），那個就是答案
#
# 【複雜度】時間 O(log n)、空間 O(1)


class Solution:
    def firstBadVersion(self, n: int) -> int:
        # 答案可能在的範圍：版本 1 ~ n（版本從 1 開始數）
        left, right = 1, n

        # left == right 時範圍只剩一個，它一定是答案，就不用再找了
        # 不能寫 <=：left == right 時 right = mid 不會讓範圍變小，會無限迴圈
        while left < right:
            mid = (left + right) // 2

            if isBadVersion(mid):
                # 壞的：答案在 mid 或左邊，mid 可能就是答案，所以不能寫 mid - 1
                right = mid
            else:
                # 好的：答案一定在右邊，mid 可以丟掉
                left = mid + 1

        # 迴圈結束時 left == right，指著第一個壞版本
        return left


if __name__ == "__main__":
    print(Solution().firstBadVersion(5))   # 預期：4