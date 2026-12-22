class Solution(object):
    def eventualSafeNodes(self, graph):
        """
        :type graph: List[List[int]]
        :rtype: List[int]
        """
     
   
        q=[]
        result=[]
        adj=[[] for i in range(len(graph))]
        for i in range(len(graph)):
            for n in graph[i]:
                adj[n].append(i)
    
        degree = [0] * len(graph)
        for i in adj:
            for j in i:
                degree[j]+=1

    
        for i in range(len(graph)):
            if degree[i]==0:
                q.append(i)
        while q:
            curr=q.pop(0)
            result.append(curr)
            for i in adj[curr]:
                degree[i]-=1
                if degree[i]==0:
                    q.append(i)
        return sorted(result)





