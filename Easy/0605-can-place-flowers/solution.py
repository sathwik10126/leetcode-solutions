class Solution(object):
    def canPlaceFlowers(self, flowerbed, n):
        """
        :type flowerbed: List[int]
        :type n: int
        :rtype: bool
        """
        c=0
        for i in range(len(flowerbed)):
            if flowerbed[i]==0:
                if (i==0 or flowerbed[i-1]==0) and (i==len(flowerbed)-1 or flowerbed[i+1]==0):
                    c+=1
                    flowerbed[i]=1
        if c>=n:
            return True
        else:
            return False
