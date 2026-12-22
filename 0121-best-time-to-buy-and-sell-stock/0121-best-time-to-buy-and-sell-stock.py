class Solution(object):
    def maxProfit(self, prices):
        """
        :type prices: List[int]
        :rtype: int
        """
        maxprofit = float("-inf")
        minprofit = float("inf")

        for i in range(len(prices)):
            minprofit = min(minprofit,prices[i])
            maxprofit = max(maxprofit,prices[i] - minprofit)
        return maxprofit