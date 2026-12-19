class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        s=""
        s1=strs[0]
        for i,char in enumerate(s1):
           if all(i<len(words) and words[i]==char for words in strs):
            s+=char
           else:
            break 
        return s     

        