class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:
        c=0
        for char in s:
            pt=t.find(char)
            st=s.find(char)
            c+=abs(st-pt)
        return c    

        