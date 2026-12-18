class Solution:
    def alternatingSum(self, nums: List[int]) -> int:
        total=0
        sign=1
        for i in range(len(nums)):
            total+=nums[i]*sign
            sign*=-1
        return total    
        