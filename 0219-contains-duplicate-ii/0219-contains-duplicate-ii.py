class Solution(object):
    def containsNearbyDuplicate(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: bool
        """
        
        visited = set(nums[:k+1])
        if len(nums) == len(visited):
            return False
        if len(visited) != k+1 :
            return True
        l = 0
        for r in range(k+1 , len(nums)):
            visited.remove(nums[l])
            visited.add(nums[r])
            l += 1
            if len(visited) <= k:
                return True
        return False




        