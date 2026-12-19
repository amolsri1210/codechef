class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        ps=""
        for word in words:
            ps+=word
            if(ps==s):
                return True
        return  False        