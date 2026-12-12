class Solution:
    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        n=len(nums)
        res=[]
        for mask in range(2**n):
            sub=[]
            temp=mask
            for i in range(n):
                if(temp%2==1):
                    sub.append(nums[i])
                temp=temp//2
            if(sub not in res):
                res.append(sub)  
        return res          


        