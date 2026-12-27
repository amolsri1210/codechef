class Solution:
    def mostFrequentEven(self, nums: list[int]) -> int:
        evens=[i for i in set(nums) if i%2==0 ]
        if not evens:
            return -1
        evens.sort()   
        return max(evens,key=nums.count)    
                
        