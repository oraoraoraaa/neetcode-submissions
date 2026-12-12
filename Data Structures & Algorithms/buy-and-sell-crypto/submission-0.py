class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        if not prices:
            return 0
        lowest = prices[0]
        max_profit = 0
        for price in prices:
            lowest = min(lowest, price)
            max_profit = max(max_profit, price - lowest)

        return max_profit
