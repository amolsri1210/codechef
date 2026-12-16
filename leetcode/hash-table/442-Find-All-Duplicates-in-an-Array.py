class Solution:
    def findDuplicates(self, nums: list[int]) -> list[int]:
        sets=set()
        arr=[]
        for i in nums:
            if i in sets:
                arr.append(i)
            else:
                sets.add(i)   
        return arr         
        