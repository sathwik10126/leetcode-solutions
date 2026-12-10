class Solution(object):
    def characterReplacement(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        l=0
        c=0
        le=0
        ml=0
        freq={}
        for r in range(len(s)):
            freq[s[r]]=freq.get(s[r],0)+1
            c=max(c,freq[s[r]])
            while (r-l+1)-c>k:
                freq[s[l]]-=1

                l+=1
            le=r-l+1
            ml=max(le,ml)
            
        return ml



        
