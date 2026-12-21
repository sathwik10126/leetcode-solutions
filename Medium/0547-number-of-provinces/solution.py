class Solution(object):
    def findCircleNum(self, isConnected):
        """
        :type isConnected: List[List[int]]
        :rtype: int
        """
        n=len(isConnected)
        adj=[[] for i in range(n)]
        for i in range(len(isConnected)):
            for j in range(len(isConnected[0])):
                if isConnected[i][j]==1 and i!=j:
                    adj[i].append(j)
                   
         
        def df(start,visited,adj):
            if visited[start]==True:
                return
            visited[start]=True
            for i in adj[start]:
                if visited[i]!=True:
                    df(i,visited,adj)
                
            
        visited=[False]*n
        c=0
        for i in range(len(visited)):
            if visited[i]==False:
                df(i,visited,adj)
                c+=1
                
       
        return c


        
