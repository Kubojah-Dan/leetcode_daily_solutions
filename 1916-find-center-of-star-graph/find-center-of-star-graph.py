class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        n = {}
        for i in range(2):
            for j in range(2):
                n[edges[i][j]] = n.get(edges[i][j], 0) + 1
        return max(n, key=n.get)