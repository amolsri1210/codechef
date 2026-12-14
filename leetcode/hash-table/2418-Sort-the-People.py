class Solution:
    def sortPeople(self, names: list[str], heights: list[int]) -> list[str]:
        paired=sorted(zip(names,heights),key=lambda x:x[1],reverse=True)
        return [name for name,height in paired]
