class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
       s=s.split()
       setp=set(pattern)
       sets=set(s)
       if len(setp)==len(sets)==len(set(zip(pattern,s))) and len(pattern)==len(s):
        return True
       else:
        return False 

        