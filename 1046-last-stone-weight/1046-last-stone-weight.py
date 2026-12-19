class Solution(object):
    def lastStoneWeight(self, stones):
        stones = [ -i for i in stones]
        heapq.heapify(stones)

        while stones:
            if len(stones) == 1:
                return -stones[0]

            x = -heapq.heappop(stones)
            y = -heapq.heappop(stones)
            res = (x-y)

            if res :
                heapq.heappush(stones , -res)
        return -stones[0] if  stones else 0
            
        