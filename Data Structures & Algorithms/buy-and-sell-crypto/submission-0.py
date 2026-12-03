class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        lowestPrice = float('inf')
        highestProfit = 0 
        for i in range (0, len(prices)):
            if prices[i] < lowestPrice:
                lowestPrice = prices[i]
            if (prices[i] - lowestPrice) > highestProfit:
                highestProfit = prices[i] - lowestPrice 
        return highestProfit
        