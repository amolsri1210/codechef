class Solution:
    def maximumProduct(self, nums: list[int]) -> int:
        nums.sort()
        product1=nums[0]*nums[1]*nums[-1]
        product2=nums[-1]*nums[-2]*nums[-3] 
        return max(product1,product2)  

        