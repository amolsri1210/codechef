class Solution:
    def reverseVowels(self, s: str) -> str:
       vowels="aeiouAEIOU"
       fvowels=[char for char in s if char in vowels]
       result=[]
       for char in s:
         if char in vowels:
            result.append(fvowels.pop())
         else:
            result.append(char)
       return "".join(result)        
