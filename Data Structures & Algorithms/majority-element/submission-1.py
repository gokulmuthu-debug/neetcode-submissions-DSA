class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        count={}
        for x in nums: count[x]=1+count.get(x, 0)
        for x in nums:
            if count[x]>(len(nums)//2): return x
        return -1