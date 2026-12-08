class Solution:
    def numSquares(self, n: int) -> int:
        #完全背包
        boundary=int(n**0.5)
        #不需要排列，组合数
        # dp[j] 要组成j最少需要多少个PS
        dp=[10**9]*(n+1)
        dp[0]=0
        for i in range(1,boundary+1):
            ps=i**2
            for j in range(ps,n+1):
                dp[j]=min(dp[j],dp[j-ps]+1)
        return dp[n]
        


        