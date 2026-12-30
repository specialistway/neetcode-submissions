class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        #那就是两个指针去比较呗
        #nee  0 3==3
        if not needle:
            return 0
        n,m=len(haystack),len(needle)
        if n<m:
            return -1
        b1,b2=31,37
        mod1,mod2=768258391,685683731
        power1,power2=1,1
        for _ in range(m):
            power1=(power1*b1)%mod1
            power2=(power2*b2)%mod2
        needleHash1,needleHash2=0,0
        windowHash1,windowHash2=0,0
        for i in range(m):
            needleHash1=(needleHash1*b1+ord(needle[i]))%mod1
            needleHash2=(needleHash2*b2+ord(needle[i]))%mod2
            windowHash1=(windowHash1*b1+ord(haystack[i]))%mod1
            windowHash2=(windowHash2*b2+ord(haystack[i]))%mod2
        for i in range(n-m+1):
            if needleHash1==windowHash1 and needleHash2==windowHash2:
                return i
            if i+m<n:
                windowHash1=(windowHash1*b1-power1*ord(haystack[i])+ord(haystack[i+m]))%mod1
                windowHash2=(windowHash2*b2-power2*ord(haystack[i])+ord(haystack[i+m]))%mod2
                windowHash1=(windowHash1+mod1)%mod1
                windowHash2=(windowHash2+mod2)%mod2
        return -1




        