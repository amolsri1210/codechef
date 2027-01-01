class Solution:
    def findMaxK(self, nums: list[int]) -> int:
        lp=[]
        for i in nums:
            if -i in nums:
                lp.append(i)
        if len(lp)==0:
            return -1
        else:
            return max(lp)        


        