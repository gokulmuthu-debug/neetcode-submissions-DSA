class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        carry=0
        n=len(digits)-1
        digits[n]+=1
        if digits[n]<=9: return digits
        carry+=1
        digits[n]=digits[n]%10
        i=n-1
        while carry and i>-1:
            digits[i]+=1
            carry-=1
            if digits[i]<=9: return digits
            carry+=1
            digits[i]=digits[i]%10
            i-=1
        if carry==0: return digits
        return [1]+digits    