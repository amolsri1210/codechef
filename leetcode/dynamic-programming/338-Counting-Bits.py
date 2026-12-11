class Solution:
    def countBits(self, n: int) -> list[int]:
        arr=[]
        for i in range(0,n+1,1):
            binary=0
            while i>0:
                rem=i%2
                binary=rem+binary
                i=i//2
                if i==0:
                    break
            arr.append(binary)       
        return arr    



        