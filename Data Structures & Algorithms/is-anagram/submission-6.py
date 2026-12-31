class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #其实我觉得复习的策略我不是很确定
        #只做那些有意思的题目吗？？
        #大概率我都整理过，不过也有可能漏掉，漏掉也无所谓吧
        if len(s)!=len(t):
            return False
        count=[0]*26
        for i in range(len(s)):
            count[ord(s[i])-ord('a')]+=1
            count[ord(t[i])-ord('a')]-=1
        for val in count:
            if val!=0:
                return False
        return True

        