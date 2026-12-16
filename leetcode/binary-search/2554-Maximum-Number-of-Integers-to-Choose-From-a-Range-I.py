class Solution:
    def maxCount(self, banned: list[int], n: int, maxSum: int) -> int:
        setonce=set()
        c=0
        banned_set=set(banned)
        for i in range(1,n+1,1):
            if ((c+i)>maxSum):
                break
            elif i in banned_set:
                continue
            else:
                setonce.add(i)
                c+=i  
        return len(setonce)          
        