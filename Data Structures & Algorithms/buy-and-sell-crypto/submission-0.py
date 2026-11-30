class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        buy = prices[0]
        p = 0

        for sell in prices:
            buy = min(buy, sell)
            p = max(p, sell - buy)

        return p
        