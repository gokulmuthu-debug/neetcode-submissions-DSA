class Solution:
    def search(self, nums: List[int], target: int) -> bool:
        lo, hi, pt = 1, len(nums)-1, -1
        while lo<=hi:
            if nums[lo]<nums[lo-1]:
                pt=lo
                break
            elif nums[hi]<nums[hi-1]:
                pt=hi
                break
            hi-=1
            lo+=1
        l1, r1, l2, r2 = 0, pt-1, pt, len(nums)-1
        if pt==-1: l1, r1, l2, r2 = 0, len(nums)-1, 0, -1
        if r2-l2 > r1-l1: l1, r1, l2, r2 = l2, r2, l1, r1
        while l1<=r1:
            mid=(l1+r1)//2
            if nums[mid]<target: l1=mid+1
            elif nums[mid]>target: r1=mid-1
            else: return True
        while l2<=r2:
            mid=(l2+r2)//2
            if nums[mid]<target: l2=mid+1
            elif nums[mid]>target: r2=mid-1
            else: return True
        return False