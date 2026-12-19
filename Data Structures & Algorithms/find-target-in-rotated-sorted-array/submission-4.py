class Solution:
    def search(self, nums: List[int], target: int) -> int:
        lo, hi = 0, len(nums)-1
        pt=-1
        while lo<=hi:
            if lo+1<len(nums) and nums[lo+1]<nums[lo]:
                pt=lo+1
                break
            if hi>0 and nums[hi-1]>nums[hi]:
                pt=hi
                break
            lo+=1
            hi-=1
        if pt==-1:
            l, r = 0, len(nums)-1
            while l<=r:
                mid=(l+r)//2
                if nums[mid]<target: l=mid+1
                elif nums[mid]>target: r=mid-1
                else: return mid
            return -1
        l1, r1 = 0, pt-1
        l2, r2 = pt, len(nums)-1
        if (r1-l1)<(l1-r1):
            while l1<=r1:
                mid=(l1+r1)//2
                if nums[mid]<target: l1=mid+1
                elif nums[mid]>target: r1=mid-1
                else: return mid
            while l2<=r2:
                mid=(l2+r2)//2
                if nums[mid]<target: l2=mid+1
                elif nums[mid]>target: r2=mid-1
                else: return mid
        else:
            while l2<=r2:
                mid=(l2+r2)//2
                if nums[mid]<target: l2=mid+1
                elif nums[mid]>target: r2=mid-1
                else: return mid
            while l1<=r1:
                mid=(l1+r1)//2
                if nums[mid]<target: l1=mid+1
                elif nums[mid]>target: r1=mid-1
                else: return mid
        return -1