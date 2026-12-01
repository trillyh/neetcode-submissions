class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        for i in range(1, len(prices)):
            if prices[i] > prices[i-1]:
                print(f"buy {prices[i-1]} sell {prices[i]}")
                profit += (prices[i] - prices[i-1])
        return profit
        