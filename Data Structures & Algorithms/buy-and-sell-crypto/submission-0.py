class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if not prices or len(prices) <= 1: return 0
        # 10 1 5
        # I buy on 1 and sell on 5
        # 10 1 5 15
        #I buy at 10 and sell at 15 profit = 5
        #but if i buy at 1 and ell at 15 profit = 14
        # so sell decision at 5 = no
        # buy decision at 10 = no
        #constraint says a single day. 
        # i keep track of min so far and at anytime later calculate the maximum prof

        minSoFar = prices[0]

        maxProfit = 0

        for i in range(len(prices)):
            currPrice = prices[i]
            # if I were to sell, currPrice should be > minSoFar
            if currPrice > minSoFar:
                maxProfit = max(maxProfit, currPrice - minSoFar)
            #update minSoFar, this can be in else as well
            minSoFar = min(currPrice, minSoFar)
        return maxProfit