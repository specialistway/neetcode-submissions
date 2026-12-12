class Solution:
    def buildMatrix(self, k: int, rowConditions: List[List[int]], colConditions: List[List[int]]) -> List[List[int]]:
        #我打算自己写一遍试试！
        def topo(Condition):
            #怎么判断环的来着
            #先构个图
            indegree=[0]*(k+1)
            adj=defaultdict(list)
            #先建图
            for u,v in Condition:
                adj[u].append(v)
                indegree[v]+=1
            q=deque()
            order=[]
            for i in range(1,k+1):
                if not indegree[i]:
                    q.append(i)
            while q:
                cur=q.popleft()
                #应该是出队的时候加入吧
                order.append(cur)
                for node in adj[cur]:
                    indegree[node]-=1
                    if not indegree[node]:
                        q.append(node)
            return order
            
        row_order=topo(rowConditions)
        if len(row_order)!=k:
            return []
        col_order=topo(colConditions)
        if len(col_order)!=k:
            return []
        res=[[0]*k for _ in range(k)]
        #col index num在第几列
        col_index=[0]*(k+1)
        for i in range(k):
            col_index[col_order[i]]=i
        for i in range(k):
            #第i个数在第i行但是在第几列呢？
            res[i][col_index[row_order[i]]]=row_order[i]
        return res

        