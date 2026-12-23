class Solution(object):
    def canCompleteCircuit(self, gas, cost):
        if sum(gas) < sum(cost):
            return -1
        ans = 0
        tank = 0
        for i in range(len(gas)):
            tank += (gas[i] - cost[i])
            if tank < 0:
                ans = i + 1
                tank = 0
            
        return ans