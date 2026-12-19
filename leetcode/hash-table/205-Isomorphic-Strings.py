class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        sets=set(s)
        sett=set(t)
        if(len(sets)==len(sett)==len(set(zip(s,t)))):
            return True
        else:
            return False    
        