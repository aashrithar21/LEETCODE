class Solution(object):
    def subsets(self, nums):
        result = []
        def backtrack(nums , order):
            result.append(order)
            for i in range(len(nums)):
                backtrack(nums[i+1:], order+[nums[i]])

        backtrack(nums , [])
        return result