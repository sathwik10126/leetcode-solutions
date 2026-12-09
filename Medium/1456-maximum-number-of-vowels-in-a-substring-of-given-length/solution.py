class Solution(object):
    def maxVowels(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        c=0
        l=0
        mc=0
        for i in range(len(s)):
            if s[i] in "aeiou":
                c+=1
            if i-l+1==k:
                mc=max(mc,c)
                if s[l] in "aeiou":
                    c-=1
                l+=1
            
        return mc

            
