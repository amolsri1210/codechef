class Solution:
    def reverseWords(self, s: str) -> str:
        out=""
        for char in s.split():
            chrc=char[::-1]
            out+=chrc+" " 
        out=out.rstrip()      
        return out    
        