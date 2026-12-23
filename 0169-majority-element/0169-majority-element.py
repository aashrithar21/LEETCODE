class Solution(object):
    def majorityElement(self, nums):
        dic = {}
        #count = 0
        for i in  range(len(nums)):
            if nums[i] in dic:
                dic[nums[i]] += 1
            else:
                dic[nums[i]] = 1
        
        for key , value in dic.items():
            if value > (len(nums) // 2):
                return key
    

        
        