class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, r = 0, 1
        maxP = 0

        while r < len(prices):
            # a profit can be made
            if prices[r] > prices[l]:
                cProfit = prices[r] - prices[l]
                maxP = max(cProfit, maxP)
            else:
                l = r
            r += 1
        return maxP