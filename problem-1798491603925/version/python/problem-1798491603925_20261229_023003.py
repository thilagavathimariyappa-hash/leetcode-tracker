# Last updated: 12/29/2026, 2:30:03 AM
1class Solution:
2    def maxProfit(self, prices):
3        min_prices=prices[0]
4        max_profit=0
5        for price in prices:
6            min_prices=min(price,min_prices)
7            max_profit=max(max_profit,price-min_prices)
8        return max_profit