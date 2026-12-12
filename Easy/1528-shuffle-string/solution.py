class Solution(object):
    def restoreString(self, s, indices):
        """
        :type s: str
        :type indices: List[int]
        :rtype: str
        """
        r=[""]*len(indices)
        for i in range(len(indices)):
            r[indices[i]]=s[i]
        return "".join(r)
