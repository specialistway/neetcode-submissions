class CountSquares:
    #它这个是用set去查吧
    #就是这个点和已经有的点，可以存数组的
    #但是使用什么方法计算呢，怎么查找有没有对应的点呢
    #跟我想到一块去了

    def __init__(self):
        self.ptsCount=defaultdict(lambda:defaultdict(int))


    def add(self, point: List[int]) -> None:
        self.ptsCount[point[0]][point[1]]+=1
    def count(self, point: List[int]) -> int:
        #在竖轴上面遍历
        res=0
        x1,y1=point
        for y2,cnt in self.ptsCount.get(x1,{}).items():
            side=y2-y1
            if side==0:
                continue
            x3,x4=x1+side,x1-side
            for x in (x3,x4):
                counts=self.ptsCount.get(x,{})
                res+=cnt*counts.get(y1,0)*counts.get(y2,0)
        return res 
        
