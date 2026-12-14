class Solution:
    def frequencySort(self, s: str) -> str:
        ss=""
        for char in sorted(set(s),key=s.count,reverse=True):
            ss+=char*s.count(char)
        return ss    