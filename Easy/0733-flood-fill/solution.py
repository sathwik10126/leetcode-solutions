class Solution(object):
    def floodFill(self, image, sr, sc, color):
        """
        :type image: List[List[int]]
        :type sr: int
        :type sc: int
        :type color: int
        :rtype: List[List[int]]
        """
        m=len(image)
        n=len(image[0])
        orginal=image[sr][sc]

        if orginal==color:
            return image
        
        def dfs(i,j):
            if i<0 or i>=m or j<0 or j>=n:
                return
            if image[i][j]!=orginal:
                return 
            image[i][j]=color

            dfs(i-1,j)
            dfs(i+1,j)
            dfs(i,j-1)
            dfs(i,j+1)

            return image
        return dfs(sr,sc)
