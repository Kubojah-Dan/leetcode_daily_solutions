class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        i = 0
        n = len(s)
        for word in words:
            if i == n:
                return True
            length = len(word)
            if word != s[i:i + length]:
                return False
            i += length
        
        return i == n