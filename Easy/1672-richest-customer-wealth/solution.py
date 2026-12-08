class Solution(object):
    def maximumWealth(self, accounts):
        """
        :type accounts: List[List[int]]
        :rtype: int
        """
        ans=0
        for i in accounts:
            s=0
            l=0
            while l<len(i):
                s+=i[l]
                l+=1
            ans=max(ans,s)
        return ans
        
