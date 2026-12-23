class Solution(object):
    def maxProfit(self, prices):
        l = 0
        best = 0
        for r in range(1, len(prices)):
            if prices[r] < prices[l]:
                l = r
            else:
                profit = prices[r] - prices[l]
                if profit > best:
                    best = profit
        
        return best
                
            

            
        