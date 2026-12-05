class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        #dp[i][k] 从前i个数字里面选，目标为k总共有几种方法？？
        #dp[j]+=dp[j-num]
        # dp=defaultdict(int)
        if sum(nums)<abs(target) or (sum(nums)-abs(target))%2 :
            return 0
        t=(sum(nums)-abs(target))//2
        dp=[0]*(t+1)
        dp[0]=1
        for num in nums:
            for j in range(t,num-1,-1):
                dp[j]+=dp[j-num]
        return dp[t]
