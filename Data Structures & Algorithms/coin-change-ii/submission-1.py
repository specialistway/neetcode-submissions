class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        #不同的组合数
        # 大胆定义
        # dp[j]是组合出j面值有几种组合数
        # dp[j]+=dp[j-coin]
        dp=[0]*(amount+1)
        dp[0]=1
        for coin in coins:
            for j in range(coin,amount+1):
                dp[j]+=dp[j-coin]
        return dp[amount]
        