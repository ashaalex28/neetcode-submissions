class Solution:
    def maxProfit(self, prices: List[int]) -> int:
       maxProfit=0
       lowestPrice=prices[0]
       for price in prices:
        lowestPrice=min(lowestPrice,price)
        sellPrice=price
        profit=sellPrice-lowestPrice
        maxProfit=max(maxProfit,profit)
       return maxProfit