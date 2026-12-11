class Solution:
    def reverseBits(self, n: int) -> int:
        res=0
        for i in range(32):
            rem=n%2
            res=res*2+rem
            n=n//2
        return res    
           


        