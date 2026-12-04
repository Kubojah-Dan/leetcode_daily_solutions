class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        st = list(s)
        n = len(st)

        for i in range(n):
            if st[i] == st[n - i - 1]:
                return i
        return -1
