class Solution(object):
    def canFinish(self, numCourses, prerequisites):
        """
        :type numCourses: int
        :type prerequisites: List[List[int]]
        :rtype: bool
        """
        q=[]
        c=0
        res=[]
        adj=[[]for i in range(numCourses)]
        indegree=[0]*numCourses
        for u,v in prerequisites:
            adj[u].append(v)
        
        for i in adj:
            for j in i:
                indegree[j]+=1
        for i in range(len(indegree)):
            if indegree[i]==0:
                q.append(i)
        while q:
            curr=q.pop(0)
            res.append(curr)
            c+=1
            for i in adj[curr]:
                indegree[i]-=1
                if indegree[i]==0:
                    q.append(i)
        return c==numCourses
