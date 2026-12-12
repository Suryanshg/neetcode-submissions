class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # state: dp[i][j] => # of possible unique paths from grid[i][j] to grid[m - 1][n - 1]
        # choices: Either move down or right
        # recurrence: dp[i][j] = dp[i + 1][j] + dp[i][j + 1]
        # base case: dp[m - 1][n - 1] = 1, dp[m][*] = 0, dp[*][n] = 0

        

        dp = [[0 for _ in range(n + 1)] for _ in range(m + 1)]
        dp[m - 1][n - 1] = 1

        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1 , -1):
                if i == m - 1 and j == n - 1:
                    continue
                dp[i][j] = dp[i + 1][j] + dp[i][j + 1]
        

        return dp[0][0]