class Solution(object):
    def countGoodSubstrings(self, s):
        """
        :type s: str
        :rtype: int
        """
        res=""
        l=0
        r=0
        c=0
        while r<len(s):
            if r-l+1==3:
                if len(set(s[l:r+1]))==3:
                    c+=1
                l+=1
            r+=1
        return c
    
