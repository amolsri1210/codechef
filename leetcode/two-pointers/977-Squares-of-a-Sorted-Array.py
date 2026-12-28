class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        out=[]
        for i in nums:
            s=i*i
            out.append(s)
        out.sort()
        return out    

        