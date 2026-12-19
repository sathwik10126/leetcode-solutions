class Solution(object):
    def validStrings(self, n):
        """
        :type n: int
        :rtype: List[str]
        """
        res=[]
        def bi(s):
            if len(s)==n:
                res.append(s)
                return 
            if len(s)==0 or s[-1]!="0":
                bi(s+"0")
            bi(s+"1")
        bi("")

        return res

        
