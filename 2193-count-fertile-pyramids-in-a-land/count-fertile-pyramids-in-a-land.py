class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])
        dp = [[-1] * n for _ in range(m)]
        res = 0

        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                if grid[i][j] == 1:
                    if i == m - 1 or j == 0 or j == n - 1:
                        dp[i][j] = 0

                    else:
                        dp[i][j] = min(dp[i + 1][j - 1], dp[i + 1][j], dp[i + 1][j + 1]) + 1

                    res += dp[i][j]

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    if i == 0 or j == 0 or j == n - 1:
                        dp[i][j] = 0
                    else:
                        dp[i][j] = min(dp[i - 1][j - 1], dp[i - 1][j], dp[i - 1][j + 1]) + 1

                    res += dp[i][j]

        return res