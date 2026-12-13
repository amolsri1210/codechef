class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        arr=[]
        for num in range(1,len(nums)+1):
            cnt=nums.count(num)
            if(cnt>1):
                arr.insert(0,num)
            elif(cnt==0):
                arr.append(num)        
        return arr            
        