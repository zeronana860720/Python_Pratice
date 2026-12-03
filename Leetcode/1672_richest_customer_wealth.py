class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        richest = 0
        for customer in accounts:
            wealth = sum(customer)         # 這位客戶的財富
            if wealth > richest:              # 比目前最有錢的還多？
                richest = wealth
        return richest

    # 生成式寫法
    # return max(sum(customer) for customer in accounts)