class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        res=strs[0]
        for s in strs:
            if not res: return ""
            i=0
            while i<len(s):
                if i>=len(res) or s[i]!=res[i]: break
                i+=1
            res=res[:i]
        return res