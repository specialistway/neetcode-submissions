class Solution:
    def canTraverseAllPairs(self, nums: List[int]) -> bool:
        #可达性
        #这是联通图吗
        #undirected
        #topo bfs
        #smallest prime factor 得有一个质数列表
        #只要有一个相同 质因数就行了
        N=len(nums)
        if N==1:
            return True
        if any(num==1 for num in nums):
            return False
        MAX=max(nums)
        sieve=[0]*(MAX+1)
        p=2
        while p*p<=MAX:
            if sieve[p]==0:
                for composite in range(p*p,MAX+1,p):
                    sieve[composite]=p
            p+=1
        #建图了
        adj=defaultdict(list)
        for i in range(N):#编号
            num=nums[i]
            if sieve[num]==0:
                adj[num+N].append(i)
                adj[i].append(num+N)
                continue
            while num>1:
                prime=sieve[num] if sieve[num]!=0 else num
                adj[i].append(N+prime)
                adj[N+prime].append(i)
                while num%prime==0:
                    num//=prime
        visit=set()
        q=deque([0])
        visit.add(0)
        while q:
            node=q.popleft()
            for nei in adj[node]:
                if nei not in visit:
                    visit.add(nei)
                    q.append(nei)
        # if len(visit)!=N:#为啥不能这样判断呢 因为有虚拟节点 好多个虚拟节点呢
        #     return False
        for i in range(N):
            if i not in visit:
                return False
        return True









        