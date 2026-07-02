class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        ## Sliding Window
        # i = 0
        # profit_max = 0
        # while i < len(prices)-1:
        #     j = i+1
        #     while j<len(prices) and prices[j]>prices[i]:
        #         profit_max = max(prices[j] - prices[i], profit_max)
        #         j += 1
        #     i = j
        # return profit_max

        i,j = 0,1
        maxP = 0
        while j < len(prices):
            if prices[i]<prices[j]:
                maxP = max(maxP, prices[j] - prices[i])
            else:
                i = j
            j += 1
        return maxP