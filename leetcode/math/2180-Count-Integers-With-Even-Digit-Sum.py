class Solution:
    def countEven(self, num: int) -> int:
        c=0
        for i in range(2,num+1,1):
            res=0
            while i>0:
                res+=i%10
                i=i//10
            if(res%2==0 and res<=num):
                c+=1
        return c            
            
        