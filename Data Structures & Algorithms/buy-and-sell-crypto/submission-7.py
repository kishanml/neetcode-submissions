class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        n = len(prices)
        max_profit = 0
        for i in range(n):
            cur = prices[i]
            for j in range(i+1, n):
                if prices[j]>cur:
                    max_profit = max(max_profit, prices[j]-cur)
        return max_profit

