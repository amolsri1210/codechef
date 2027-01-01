class Solution:
    def distinctAverages(self, nums: list[int]) -> int:
        avg=set()
        while len(nums)!=0:
          minm=min(nums)
          maxm=max(nums)
          av=(minm+maxm)/2
          avg.add(av)
          nums.remove(minm)
          nums.remove(maxm)
        return len(avg)  
            
        