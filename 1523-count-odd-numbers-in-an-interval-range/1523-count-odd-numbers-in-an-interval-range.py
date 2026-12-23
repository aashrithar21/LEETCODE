class Solution(object):
    def countOdds(self, low, high):
        # count = 0
        # for i in range(low,high+1):
        #     if low % 2 != 0:
        #         count += 1
        #         if low == high :
        #             break
        #         else:
        #             low = low + 1
        #     else:
        #         low = low + 1
        return ((high + 1) // 2) - low // 2
            
