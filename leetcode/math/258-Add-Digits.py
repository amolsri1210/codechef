class Solution:
    def addDigits(self, num: int) -> int:
        res=0
        while num>0:
           res+=num%10
           num=num//10
           if(num==0):
             if(res<10):
                return res
             num=res
             res=0  
        return 0         
                


        