class Solution:
    def secondHighest(self, s: str) -> int:
        sets=set()
        for i in s:
            if i.isdigit():
                sets.add(int(i))
        ld=list(sets)
        ld.sort()
        if len(ld)>1:
            return ld[-2] 
        else:
            return -1            
