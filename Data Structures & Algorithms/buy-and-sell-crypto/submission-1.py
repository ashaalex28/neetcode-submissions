class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxProfit=0
        for i in range(len(prices)-1):
            for j in range(i+1,len(prices)):
                        profit=max(0,prices[j]-prices[i])
                        maxProfit=max(maxProfit,profit)
        return maxProfit
        