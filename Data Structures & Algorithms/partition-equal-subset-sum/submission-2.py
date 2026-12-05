class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        #能不能到达target
        if sum(nums)%2:
            return False
        target=sum(nums)//2
        #0 1 背包 选或者不选
        #dp[i]表示能不能到达i
        #dp[i]|=dp[i-num]
        dp=[False]*(target+1)
        dp[0]=True
        #这样子的话就可以用多次了吧
        for num in nums:
            for i in range(target,num-1,-1):
                dp[i]|=dp[i-num]
        return dp[target]
                

        