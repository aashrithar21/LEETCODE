class Solution(object):
    def uniqueOccurrences(self, arr):
        dic = { }
        for num in arr:
            if num in dic:
                dic[num] += 1
            else:
                dic[num] = 1
        
        freq = []

        for values in dic.values():
            if values in freq:
                return False
            freq.append(values)
        return True
        