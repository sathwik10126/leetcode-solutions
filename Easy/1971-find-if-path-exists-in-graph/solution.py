class Solution(object):
    def validPath(self, n, edges, source, destination):
        """
        :type n: int
        :type edges: List[List[int]]
        :type source: int
        :type destination: int
        :rtype: bool
        """
        adj=[[] for i in range(n+1)]
        for x,y in edges:
            adj[x].append(y)
            adj[y].append(x)
        visited=[False]*n
        res=[]
        def dfs(start,visited,adj):
            if visited[start]==True:
                return
            visited[start]=True
            res.append(start)
            for i in adj[start]:
                if visited[i]!=True:
                    dfs(i,visited,adj)
        d=dfs(source,visited,adj)
        if destination in res:
            return True
        else:
            return False
