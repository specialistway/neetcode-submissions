class Solution:
    def intToRoman(self, num: int) -> str:
        #所以就没有4000这个东西啊
        #从高位到低位处理
        mod=1000
        res=[]
        diction={4:'IV',40:'XL',400:'CD',9:'IX',90:'XC',900:'CM',
        1:'I',5:'V',10:'X',50:'L',100:'C',500:'D',1000:'M'}
        while num and mod:
            digit=num//mod
            # num-=digit*mod
            # digit*=mod
            if digit:
                num-=digit*mod
                # 5 4 9
                if digit in (4,5,9):
                    res.append(diction[digit*mod])
                else:
                    if digit>5:
                        res.append(diction[5*mod])
                        digit-=5
                    res.append(diction[mod]*digit)
            mod//=10
        return "".join(res)


