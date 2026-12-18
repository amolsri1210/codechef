class Solution:
    def separateDigits(self, nums: list[int]) -> list[int]:
        res=[]
        for i in nums:
            r=[]
            while(i>0):
                d=(i%10)
                i=i//10
                r.append(d)
            r.reverse()
            res.extend(r)
        return res        
        