class Solution:
    def findMin(self, nums: List[int]) -> int:
        res=nums[0]
        lo, hi = 1, len(nums)-1
        pt=-1
        while lo<=hi:
            if nums[lo]<nums[lo-1]:
                pt=lo
                break
            if nums[hi]<nums[hi-1]:
                pt=hi
                break
            lo+=1
            hi-=1
        if pt==-1: return res
        return min(res, nums[pt])