class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        nums.sort()
        if(len(nums)<3):
            return nums[-1]
        else:
            biggest=nums[-1]
            c=0
            for i in range(len(nums)-1,0,-1):
                if nums.count(nums[i])<2:
                  c+=1
                nums.pop()   
                if(c==2):
                   return nums.pop()
            return biggest      

        