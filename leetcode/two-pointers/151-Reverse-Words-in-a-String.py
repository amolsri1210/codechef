class Solution:
    def reverseWords(self, s: str) -> str:
        rev=s.strip()
        rev=s.split()
        rev.reverse()
        revs=""
        for i in range(len(rev)):
            revs+=rev[i]+" "
        revs=revs.rstrip()    
        return revs
        