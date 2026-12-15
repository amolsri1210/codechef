class Solution:
    def findRelativeRanks(self, score: list[int]) -> list[str]:
        arr=sorted(score,reverse=True)
        ans=[]
        for i in score:
            rank=arr.index(i)+1
            if(rank==1):
                ans.append("Gold Medal")
            elif(rank==2):
                ans.append("Silver Medal")
            elif(rank==3):
                ans.append("Bronze Medal")
            else:
                ans.append(str(rank))  
        return ans           