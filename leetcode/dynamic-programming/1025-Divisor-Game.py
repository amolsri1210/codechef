class Solution:
    def divisorGame(self, n: int) -> bool:
        moves=0
        while n>1:
            for i in range(1,n,1):
               if(n%i==0):
                n=n-i
                moves+=1
                break
        return (True if moves%2!=0 else False)          

        