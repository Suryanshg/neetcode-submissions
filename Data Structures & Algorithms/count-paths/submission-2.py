class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # state?: f(i, j) = num of unique paths to reach grid[m-1][n-1] from grid[i][j]
        # choices and their conditions?: move down (f(i + 1, j)) or right(f(i, j + 1)), 
        # base case?: f(m - 1, n - 1) = 1

        # DP
        # dp[i][j] => num of unique paths to reach grid[m - 1][n - 1] from grid[i][j]
        # reads cell on right and on bottom, double loops go backward for all values of i, j
        # base case: dp[m - 1][n - 1] = 1, dp[m][*] = 0, dp[*][n] = 0 

        dp = [[0 for _ in range(n + 1)] for _ in range(m + 1)]
        dp[m - 1][n - 1] = 1

        print(dp)

        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                if i == m - 1 and j == n - 1:
                    continue
                dp[i][j] = dp[i + 1][j] + dp[i][j + 1]

        return dp[0][0]