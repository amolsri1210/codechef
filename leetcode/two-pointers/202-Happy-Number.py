class Solution:
    def isHappy(self, n: int) -> bool:
        res=0
        while n>0:
            res+=(n%10)**2
            n=n//10
            if n==0:
                if res==1:
                    return True
                if res==4:
                    return False
                n=res
                res=0        
        return False    
