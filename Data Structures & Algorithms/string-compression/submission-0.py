class Solution:
    def compress(self, chars: List[str]) -> int:
        #o compress so we just cover write
        #我本来是想一个读一个写的，它是
        #I am craving for follow up
        #fuck!!
        #you shoudl wrtite not think well before 
        #you are not brave
        n=len(chars)
        k=i=0
        while i<n:
            chars[k]=chars[i]
            k+=1
            j=i+1
            while j<n and chars[j]==chars[i]:
                j+=1
            if j-i>1:
                for c in str(j-i):
                    chars[k]=c
                    k+=1
            #哦对了，你少了一步，更新完了一个group之后呢，需要把i直接i跳过，如果不跳过的话，就会重复地改写k，k一直加加加
            #这就是为什么不要默写
            i=j
        return k
 
        