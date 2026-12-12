class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        for i in nums:
            c=nums.count(i)
            if(c==1):
                return i
                break
        