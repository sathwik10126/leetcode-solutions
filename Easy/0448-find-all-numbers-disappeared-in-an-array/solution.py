class Solution(object):
    def findDisappearedNumbers(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """

        d={}
        r=[]
        for i in nums:
            d[i]=d.get(i,0)+1
        for i in range(1,len(nums)+1):
            if d.get(i,0)==0:
                r.append(i)
        return r

        
