class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        s=0
        for i in range(len(nums)):
            minv=nums[i]
            maxv=nums[i]
            for j in range(i,len(nums)):
                minv=min(minv,nums[j])
                maxv=max(maxv,nums[j])
                s+=maxv-minv
        return s        


        