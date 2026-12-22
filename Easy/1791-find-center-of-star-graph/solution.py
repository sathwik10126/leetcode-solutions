class Solution(object):
    def findCenter(self, edges):
        """
        :type edges: List[List[int]]
        :rtype: int
        """
        n=len(edges)+1
        visited=[False]*(n+1)
        res=[]
        adj=[[] for i in range(n+1)]
        for u,v in edges:
            adj[u].append(v)
            adj[v].append(u)
        
        for i in range(n+1):
            if len(adj[i])==n-1:
                return i

        


