class Solution:
    def minimumAverage(self, nums: List[int]) -> float:
        averages=[]
        while len(nums)>=2:
            maxm=max(nums)
            minm=min(nums)
            avg=(maxm+minm)/2
            averages.append(avg)
            nums.remove(maxm)
            nums.remove(minm)
        return min(averages)    

        
        