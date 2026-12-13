class Solution:
    def replaceDigits(self, s: str) -> str:
        chars = list(s)
        n = len(chars)

        for i in range(1, n, 2):
            if i % 2 != 0:
                ch = ord(chars[i - 1])
                chars[i] = chr(ch + int(chars[i]))
        return "".join(chars)

        