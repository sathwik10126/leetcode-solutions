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
        
        def dfs(start,end,visited,adj):
            if visited[start]==True:
                return
            if start==end:
                return True
            visited[start]=True
            for i in adj[start]:
                if visited[i]!=True:
                    if dfs(i,end,visited,adj):
                        return True
            return False
        d=dfs(source,destination,visited,adj)
        return d
           
