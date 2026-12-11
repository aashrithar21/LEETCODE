class Solution(object):
    def lengthOfLongestSubstring(self, s):
        
        left = 0
        count = 0
        hash_set = set ()
        for r in range(len(s)):
            while s[r] in hash_set:
                hash_set.remove(s[left])
                left += 1
            hash_set.add(s[r])
            count = max(count , len(hash_set))
        return count


        