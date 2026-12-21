class Solution(object):
    def canVisitAllRooms(self, rooms):
        """
        :type rooms: List[List[int]]
        :rtype: bool
        """
        def dfs(start,visited,adj):
            if visited[start]==True:
                return 
            visited[start]=True
            for i in adj[start]:
                if visited[i]!=True:
                    dfs(i,visited,adj)
            
        visited=[False]*(len(rooms))
        dfs(0,visited,rooms)
    
        if False in visited:
            return False
        else:
            return True
        

        
