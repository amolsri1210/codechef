class Solution:
    def frequencySort(self, nums: list[int]) -> list[int]:
        arr=sorted(nums,reverse=True)
        return sorted(arr,key=arr.count)
      