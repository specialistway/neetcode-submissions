class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        #dp[i]凑成i最少需要多少个coin
        # dp[j]=min(dp[j],dp[j-coin]+1)#choose or not choose
        dp=[10**9]*(amount+1)
        dp[0]=0
        #如果不能选当前的coin呢，直接continue呗
        for coin in coins:
            for j in range(coin,amount+1):
                dp[j]=min(dp[j],dp[j-coin]+1)
        return dp[amount] if dp[amount]!=10**9 else -1
        