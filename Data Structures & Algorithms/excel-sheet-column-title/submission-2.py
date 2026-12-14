class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        #傻逼王新宏
        #这个像是一种26进制吧
        res=[]
        while columnNumber:
            columnNumber-=1
            res.append(chr(ord('A')+columnNumber%26))
            columnNumber//=26
        return ''.join(reversed(res))

        