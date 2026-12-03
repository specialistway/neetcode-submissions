class Solution:
    def minEnd(self, n: int, x: int) -> int:
        #升序 且bit wise==x
        #哎其实很简单吧
        #就遍历就行了
        #如果说这一位必须是1 就代表着所有数字的这一位都是1
        #你想直接return x行不行呢？？？应该是可以的
        i=0
        n-=1
        while n:
            digit=(x>>i) &1
            # i+=1
            if not digit:
                #把x的这一位变成1
                if n&1:
                    x+= 1<<i
                n//=2
            i+=1
        return x




        