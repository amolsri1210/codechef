class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        c=0
        for char in stones:
            if char in jewels:
                c+=1
        return c        