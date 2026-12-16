class Solution:
    def sortArrayByParity(self, nums: list[int]) -> list[int]:
        arr1=[i for i in nums if i%2==0]
        arr2=[i for i in nums if i%2!=0]
        arr3=[]
        arr3.extend(arr1)
        arr3.extend(arr2)
        return arr3

        