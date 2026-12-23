class Solution(object):
    def firstUniqChar(self, s):
        dic = {}

        for chr in s:
            if chr in dic:
                dic[chr] += 1
            else:
                dic[chr] = 1
        
        for i in range(len(s)):
            if dic[s[i]] == 1:
                return i
        return -1