class Solution(object):
    def islandPerimeter(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        m=len(grid)
        n=len(grid[0])
        def dfs(i,j):
            if i<0 or i>=m or j<0 or j>=n:
                return 1
            if grid[i][j]==0:
                return 1
            if grid[i][j]==-1:
                return 0
            grid[i][j]=-1
            up=dfs(i+1,j)
            down=dfs(i-1,j)
            left=dfs(i,j-1)
            right=dfs(i,j+1)

            return left+right+up+down
        for i in range(m):
            for j in range(n):
                if grid[i][j]==1:
                    c=dfs(i,j)
        return c
