class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n=len(prices)
        lowest=[0]*n
        profit=[0]*n
        for i in range(0,n):
            lowest[i]=min(prices[0:i+1])
        for i in range(n):
            profit[i]=prices[i]-lowest[i]

        return max(profit)
        