class Solution:
    def convertToBase7(self, num: int) -> str:
        if num==0:
            return "0"
        s=""
        sign="-" if num<0 else ""
        num=abs(num)
        while(num>0):
            s+=str(num%7)
            num=num//7
        return sign+s[::-1]    

