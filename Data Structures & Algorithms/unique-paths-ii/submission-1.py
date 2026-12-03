class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        n,m=len(obstacleGrid),len(obstacleGrid[0])
        if obstacleGrid[0][0] or obstacleGrid[n-1][m-1]:
            return 0
        dp=[0]*(m+1)
        dp[m-1]=1
        for i in range(n-1,-1,-1):
            for j in range(m-1,-1,-1):
                if obstacleGrid[i][j]:
                    dp[j]=0
                else:
                    dp[j]+=dp[j+1]
        return dp[0]

        