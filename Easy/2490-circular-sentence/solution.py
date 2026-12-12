class Solution(object):
    def isCircularSentence(self, sentence):
        """
        :type sentence: str
        :rtype: bool
        """
        s=sentence.split()
        r=False
        if s[-1][-1] != s[0][0]:
            return False
        """if len(s)==1:
            if s[0][0]!=s[0][-1]:
                return False"""
        for i in range(1,len(s)):
            if s[i][0]!=s[i-1][-1]:
                return False
        return True
        
            
    

            
