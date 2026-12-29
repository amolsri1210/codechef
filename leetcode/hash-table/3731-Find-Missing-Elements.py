class Solution:
    def findMissingElements(self, nums: List[int]) -> List[int]:
        minm=min(nums)
        maxm=max(nums)
        out=[]
        for i in range(minm,maxm+1):
            if i not in nums:
                out.append(i)
        out.sort()
        return out