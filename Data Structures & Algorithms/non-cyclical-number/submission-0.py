class Solution:
    def isHappy(self, n: int) -> bool:
        seen=set()
        while n!=1:
            num=n
            sum=0
            while num:
                sum+=((num%10)*(num%10))
                num=num//10
            n=sum
            if n in seen: return False
            seen.add(n)
        return True