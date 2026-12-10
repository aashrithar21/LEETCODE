class Solution(object):
    def productExceptSelf(self, nums):
        prefix=1
        sufix=1
        res=[]
        res=[1]*len(nums)
        for i in range(len(nums)):
            res[i]=prefix
            prefix*=nums[i]

        for i in range(len(nums)-1,-1,-1):
            res[i]*=sufix
            sufix*=nums[i]
        return res