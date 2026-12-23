class Solution(object):
    def eraseOverlapIntervals(self, intervals):
        intervals.sort()
        
        count = 0
        prev = intervals[0][1]
        for s , e in intervals[1:]:
            if s < prev:
                count += 1
                prev  = min(prev , e)
            else:
                prev = e
        return count