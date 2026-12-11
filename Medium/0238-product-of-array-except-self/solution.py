class Solution(object):
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        sp=1
        p=[]
        s=[]
        ans=[0]*len(nums)
        for i in range(len(nums)):
            p.append(sp)
            sp*=nums[i]
        pp=1
        for i in range(len(nums)-1,-1,-1):
            s.append(pp)
            pp*=nums[i]

        for i in range(len(nums)):
            ans[i]=p[i]*s[(len(s)-1)-i]
        return ans
       

            
