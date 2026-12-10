class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        minbuy = prices[0]
        maxProfit = 0 
        for price in prices[1:]:
            minbuy = min(minbuy, price)
            maxProfit = max(maxProfit, price - minbuy)
        return maxProfit
        