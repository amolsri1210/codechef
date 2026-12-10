class Solution:
    def isPalindrome(self, s: str) -> bool:
        if (s=="" or s==" "):
            return True
        else:
            org=""
            for char in s:
                if(char.isalnum()):
                    org+=char.lower()            
            rev=org[::-1]
            if(org==rev):
                return True
            else:
                return False        
        