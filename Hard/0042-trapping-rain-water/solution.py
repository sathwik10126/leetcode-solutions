class Solution(object):
    def trap(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        stack = []
        max_water= 0
        n = len(height)
        curr=0
        min_height=0
        for i in range(n+1):
            if i==n   :
                cur = 0
            else:
                cur = height[i]
            while stack and cur>height[stack[-1]]:
                index = stack.pop()
                heights = height[index]
                if not stack:
                    break
                
                width=i-stack[-1]-1
                min_height=min(height[stack[-1]],cur)-heights

                curr=((min_height)*width)
                max_water+=curr
        
           
            stack.append(i)

        return max_water
            
