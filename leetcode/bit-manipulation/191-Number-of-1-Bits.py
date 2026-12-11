class Solution:
    def hammingWeight(self, n: int) -> int:
        binary=0
        while(n>0):
            rem=n%2
            binary+=rem
            n=n//2
        return binary      