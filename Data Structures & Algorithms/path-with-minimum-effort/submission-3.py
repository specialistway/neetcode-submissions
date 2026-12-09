class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        ROWS,COLS=len(heights),len(heights[0])
        minHeap=[[0,0,0]]#优先队列 下一个更新距离最短的 然后出队
        visit=set()
        directions=[[0,1],[0,-1],[1,0],[-1,0]]
        while minHeap:
            diff,r,c=heapq.heappop(minHeap)
            #因为这个diff只用用一次
            if (r,c) in visit:#为啥要有这个？？
                continue
            visit.add((r,c))
            if (r,c)==(ROWS-1,COLS-1):
                return diff
            for dr,dc in directions:
                newR,newC=r+dr,c+dc
                if (
                    newR<0 or newC<0 or
                    newR>=ROWS or newC>=COLS or
                    (newR,newC) in visit
                ):
                    continue
                nd=max(diff,abs(heights[r][c]-heights[newR][newC]))
                heapq.heappush(minHeap,[nd,newR,newC])
        # return 0

            

        