class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:
        w=0
        for i in range(k):
            if blocks[i]!='B': w+=1
        res=w
        l, r = 1, k
        while r<len(blocks):
            if blocks[l-1]=='W': w-=1
            if blocks[r]=='W': w+=1
            res=min(res, w)
            l+=1
            r+=1
        return res