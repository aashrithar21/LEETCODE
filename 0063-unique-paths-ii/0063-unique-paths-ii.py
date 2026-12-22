class Solution(object):
    def uniquePathsWithObstacles(self, obstacleGrid):
        if obstacleGrid[0][0] or obstacleGrid[-1][-1]:
            return 0
            
        row , col = len(obstacleGrid) , len(obstacleGrid[0])
        dp = [0] * col
        dp[0] = 1

        for i in range(row):
            for j in range(col):
                if i == 0 and j == 0 :
                    continue
                if obstacleGrid[i][j] == 1:
                   dp[j] = 0 
                elif j > 0 :
                    dp[j] = dp[j] + dp[j-1]

        return dp[-1]
        