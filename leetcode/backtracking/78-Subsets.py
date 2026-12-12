class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        n=len(nums)
        res=[]
        for mask in range(2**n):
            sub=[]
            temp=mask
            for i in range(n):
                if(temp%2==1):
                    sub.append(nums[i])
                temp=temp//2
            res.append(sub)
        return res            