class Solution:
    def merge(self, l, r):
        res=[]
        i=j=0
        while i<len(l) and j<len(r):
            if l[i]<=r[j]:
                res.append(l[i])
                i+=1
            else:
                res.append(r[j])
                j+=1
        if i<len(l): res=res+l[i:]
        if j<len(r): res=res+r[j:]
        return res
    def merge_sort(self, arr, lo, hi):
        if lo==hi: return [arr[lo]]
        if lo<hi:
            mid=(lo+hi)//2
            l=self.merge_sort(arr, lo, mid)
            r=self.merge_sort(arr, mid+1, hi)
            res=self.merge(l, r)
            return res
    def sortArray(self, nums: List[int]) -> List[int]:
        return self.merge_sort(nums, 0, len(nums)-1)