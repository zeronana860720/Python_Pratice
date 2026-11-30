class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        jewel_set = set(jewels)    # 把稀有道具清單變成 set
        count = 0
        for stone in stones:       # 一個一個看背包裡的道具
            if stone in jewel_set:
                count += 1
        return count