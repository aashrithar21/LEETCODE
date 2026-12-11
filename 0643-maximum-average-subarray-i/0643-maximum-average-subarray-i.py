class Solution(object):
    def findMaxAverage(self, nums, k):
        
        l = 0
        total = float(sum(nums[:k]))
        res = float(total)
        for r in range(k , len(nums)):
            total +=  nums[r]
            total -= nums[l]
            res = max(res , total)
            l += 1
        return float(res/k)
        