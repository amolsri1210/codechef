class Solution:
    def minimumAbsDifference(self, arr: list[int]) -> list[list[int]]:
        arr.sort()
        out=[]
        minm=float('inf')
        for i in range(len(arr)-1):
            small=arr[i+1]-arr[i]
            if (small<minm):
              minm=small
              out=[[arr[i],arr[i+1]]]
            elif(minm==small):
              out.append([arr[i],arr[i+1]])   
        return out
