class Solution:
    def minOperations(self, nums: list[int], x: int) -> int:
        target = sum(nums)-x

        if target==0:
            return len(nums)
        l=0
        s=0
        max_len=-1
        for r in range(len(nums)):
            s+=nums[r]
            while s>target and l<=r:
                s-=nums[l]
                l+=1
        
        
            if target==s:
                max_len=max(max_len,r-l+1)
        if max_len==-1:
            return -1
        else:
            return len(nums)-max_len
