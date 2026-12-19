class Solution(object):
    def kClosest(self, points, k):
        heap = []
        
        for x , y in points:
            d = x**2 + y**2
            heapq.heappush(heap,(d,[x, y]))
        res = []
        for i in range(k):
            d,r = heapq.heappop(heap)
            res.append(r)
        
        return res
        