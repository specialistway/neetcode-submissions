class Solution:
    def romanToInt(self, s: str) -> int:
        #很简单 要么看一个 要么看两个
        #建立一个字典吧
        index={
            'I':1,
            'V':5,
            'X':10,
            'L':50,
            'C':100,
            'D':500,
            'M':1000
        }
        prev=index[s[0]]
        res=prev
        for i in range(1,len(s)):
            digit=index[s[i]]
            res+=digit
            # prev=digit
            #如果要添加的话，下一轮要跳过next_digit 具体的做法是减掉2* prev
            if prev and digit>prev:
                res-=2*prev
                prev=None
            else:
                prev=digit
        return res



        

        