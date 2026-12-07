class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        start=0
        for i in range(len(nums)):
            if nums[i]!=nums[start]:
                start+=1
                nums[i],nums[start]=nums[start],nums[i]
                
        return start+1
