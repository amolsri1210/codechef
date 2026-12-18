class Solution:
    def alternateDigitSum(self, n: int) -> int:
       total=0
       sign=1
       for char in str(n):
          total+=int(char)*sign
          sign*=-1
       return total  