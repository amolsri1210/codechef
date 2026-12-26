class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        outs=set()
        for i in bulbs:
            c=bulbs.count(i)
            if(c%2!=0):
                outs.add(i)
        out=list(outs)
        out.sort()
        return out