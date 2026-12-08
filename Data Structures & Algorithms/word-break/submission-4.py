class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        #如何判断一个单词在不在字典里面呢？？
        #这个是可以用无限次的 所以外层是j
        #倒着还是正着呢？？ dp[i]表示从i到结尾能否用wordDict表示
        # dp[i] |=dp[i+l]
        #所以j肯定要倒着来
        n=len(s)
        dp=[False]*(n+1)
        dp[n]=True
        for j in range(n-1,-1,-1):
            for w in wordDict:
                if j+len(w)<=n and w==s[j:j+len(w)]:
                    dp[j] |=dp[j+len(w)]
                if dp[j]:
                    break
        return dp[0]


        