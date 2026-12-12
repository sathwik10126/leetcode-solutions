class Solution(object):
    def numJewelsInStones(self, jewels, stones):
        """
        :type jewels: str
        :type stones: str
        :rtype: int
        """
        r=stones
        for i in jewels:
            stones=stones.replace(i,"")
        x=abs(len(stones)-len(r))
        return x
            
