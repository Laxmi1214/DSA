class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        max_profit = 0
        left = 0
        # right = left + 1

        for right in range(1, len(prices)):
            if prices[right] < prices[left]:
                left = right
            profit = prices[right] - prices[left]
            max_profit = max(max_profit, profit)

        if max_profit > 0:
            return max_profit
        else:
            return 0
