class Solution(object):
    def longestCommonPrefix(self, strs):
        """
        :type strs: List[str]
        :rtype: str
        """
        s=[]
        freq={}
        cs=[]
        for i in strs:
            for j in range(1,len(i)+1):
                s.append(i[0:j])            
        for i in s:
            freq[i]=freq.get(i,0)+1
            if(freq[i]==len(strs)):
                cs.append(i)
        if len(cs)==0:
            return ""
        else:
            return max(cs)
        
        



