class Solution:
    def minimumDifference(self, nums: List[int], k: int) -> int:
        nums.sort()
        res=nums[k-1]-nums[0]
        l, r = 1, k
        while r<len(nums):
            res=min(res, nums[r]-nums[l])
            l+=1
            r+=1
        return res