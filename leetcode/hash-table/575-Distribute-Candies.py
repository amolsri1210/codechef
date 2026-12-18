class Solution:
    def distributeCandies(self, candyType: list[int]) -> int:
        maxm=len(candyType)//2
        unique=set(candyType)
        if maxm>len(unique):
            return len(unique)
        else:
            return maxm    