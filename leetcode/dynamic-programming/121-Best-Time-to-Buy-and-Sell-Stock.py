class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        minm=float('inf')
        maxp=0
        for price in prices:
            minm=min(minm,price)
            profit=price-minm
            maxp=max(profit,maxp)
        return maxp    


        