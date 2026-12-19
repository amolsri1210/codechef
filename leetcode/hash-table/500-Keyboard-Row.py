class Solution:
    def findWords(self, words: list[str]) -> list[str]:
        arr=[]
        row1="qwertyuiop"
        row2="asdfghjkl"
        row3="zxcvbnm"
        for i in words:
            w=i.lower()
            if all(ch in row1 for ch in w) or all(ch in row2 for ch in w) or all(ch in row3 for ch in w):
                arr.append(i)
        return arr        

        