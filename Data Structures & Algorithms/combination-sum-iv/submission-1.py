class Solution:
    def combinationSum4(self, nums: List[int], target: int) -> int:
        #排列 所以先枚举j再枚举num 因为可以 121
        # dp[j]表示有加到j多少种排列数
        dp=[0]*(target+1)
        dp[0]=1
        for j in range(1,target+1):
            for num in nums:
                if j<num:
                    #说明当前的数字不可用啊
                    continue
                dp[j]+=dp[j-num]
        return dp[target]

        