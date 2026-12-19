class Solution(object):
    def kWeakestRows(self, mat, k):
        #self.mat = mat
        #self.k = k
        heap = []
        for i in range(len(mat)):
            heapq.heappush(heap , (sum(mat[i]), i))
        result = []
        for i in range(k):
            s , i = heapq.heappop(heap)
            result.append(i)
        
        return result



