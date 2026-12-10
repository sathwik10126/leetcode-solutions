class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        cm = nums[0]
        mp = nums[0]

        ans = nums[0]
        for r in range(1,len(nums)):
            if nums[r]<0:
                cm,mp=mp,cm

            cm = max(nums[r], cm * nums[r])
            mp = min(nums[r],mp * nums[r])
            ans = max(ans,cm)

        return ans
