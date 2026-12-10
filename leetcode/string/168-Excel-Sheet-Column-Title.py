class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        if columnNumber<=26:
            return chr(columnNumber+64)
        else:
            temp=columnNumber
            arr=[]
            while temp!=0:
                digit=temp%26
                if digit==0:
                    arr.append(26)
                    temp=(temp//26)-1
                else:       
                    arr.append(digit)
                    temp=temp//26
            arr.reverse()    
            return "".join(chr(x+64) for x in arr)       
        