class Solution(object):
    def validPath(self, n, edges, source, destination):
        """
        :type n: int
        :type edges: List[List[int]]
        :type source: int
        :type destination: int
        :rtype: bool
        """
        class Graph:
            def __init__(self,vertices):
                self.v=vertices
                self.adj=[[] for i in range(self.v)]
            def addedge(self,x,y):
                self.adj[x].append(y)
                self.adj[y].append(x)
        g1=Graph(n)
        for i in edges:
            g1.addedge(i[0],i[1])
        visited=[False]*n
        res=[]
        def dfs(start,visited,adj):
            if visited[start]==True:
                return
            visited[start]=True
            res.append(start)
            for i in adj[start]:
                if visited[i]!=True:
                    dfs(i,visited,g1.adj)
        d=dfs(source,visited,g1.adj)
        if destination in res:
            return True
        else:
            return False
