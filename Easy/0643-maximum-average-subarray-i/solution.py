class Solution(object):
    def findMaxAverage(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: float
        """
        
        curr_sum=0
        max_avg=float('-inf')
        l=0
        r=0
        while r<len(nums):
            curr_sum+=nums[r]
            if r-l+1==k:
                avg=(curr_sum/float(k))
                max_avg=max(max_avg,avg)
        
                curr_sum-=nums[l]
                l+=1
            r+=1
        return float(max_avg)

        
