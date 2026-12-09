class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        l=0
        ri=0
        st=[]
        si=0
        while ri<len(s):        
            while s[ri] in st:
                st.remove(s[l])
                l+=1
            st.append(s[ri])
            si=max(si,ri-l+1)
            ri+=1
        return si

        
