class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        sets=set()
        for x in nums1:
           if x in nums2:
                sets.add(x)
        return list(sets)        

        