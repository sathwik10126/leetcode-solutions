class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        cs = 0
        ms = 0
        max_sum=nums[0]
        min_sum=nums[0]
        ans = float("-inf")
        ts = sum(nums)
        for i in range(len(nums)):

            
            cs=max(nums[i], cs + nums[i])
            max_sum=max(max_sum,cs)

            ms = min(nums[i], ms + nums[i])
            min_sum=min(min_sum,ms)
        if max_sum<0:
            return max_sum
            
        return max(max_sum, ts - min_sum)
