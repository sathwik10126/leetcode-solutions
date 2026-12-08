class Solution(object):
    def removeElement(self, nums, val):
        """
        :type nums: List[int]
        :type val: int
        :rtype: int
        """
        l=0
        for i in nums:
            if i !=val:
                nums[l]=i
                l+=1
        return l
