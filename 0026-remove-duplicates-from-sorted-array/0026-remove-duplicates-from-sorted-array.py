class Solution(object):
    def removeDuplicates(self, nums):
        temp = [ ]
        duplicates = []
        #nums = nums.sort()
        for i in nums:
            if i in temp :
                duplicates.append(i)
            else:
                temp.append(i)
        nums [:] = []
        nums.extend(temp)
