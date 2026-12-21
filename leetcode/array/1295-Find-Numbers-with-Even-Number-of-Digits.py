class Solution:
    def findNumbers(self, nums: list[int]) -> int:
        c=0
        for i in nums:
            d=0
            while i>0:
              d+=1
              i=i//10
            if d%2==0:
              c+=1
        return c      

             

        