class Solution:
    def isValid(self, word: str) -> bool:
        if (len(word)<3):
            return False
        v=c=0    
        for char in word:
         if not char.isalnum():
            return False
         if char.lower() in "aeiou":
            v+=1
         elif char.isalpha():
            c+=1
        return v>0 and c>0          
        