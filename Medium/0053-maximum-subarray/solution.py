class Solution(object):
    def maxSubArray(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        cs=0
        ms=float("-inf")
        for i in range(len(nums)):
            cs=max(nums[i],cs+nums[i])
            ms=max(cs,ms)
        return ms
