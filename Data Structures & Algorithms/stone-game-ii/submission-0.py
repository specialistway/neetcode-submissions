class Solution:
    def stoneGameII(self, piles: List[int]) -> int:
        #dfs
        #剩下能拿到石头从几开始 dfs的值表示能拿到拿到石头的最大价值
        #剩余总价值-对手能拿到的最大价值呗
        #直接在piles原地改吗？？
        #还是先用一个f吧
        n=len(piles)
        for i in range(n-2,-1,-1):
            piles[i]+=piles[i+1]
        from functools import lru_cache
        @lru_cache(None)
        def dfs(i,m):
            #这里其实是一个优化吧，也是一个边界的检查，因为i不能超过 i+x也不能超过
            #兜住边界
            if i+2*m>=n:
                return piles[i]
            return piles[i]-min(dfs(i+x,max(x,m)) for x in range(1,1+2*m))
        return dfs(0,1)


        