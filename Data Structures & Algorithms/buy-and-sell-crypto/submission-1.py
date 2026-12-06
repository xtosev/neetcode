class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxP = 0
        minP = prices[0]
        for sell in prices:
            minP= min(minP, sell)
            maxP= max(maxP, sell - minP)
        return maxP