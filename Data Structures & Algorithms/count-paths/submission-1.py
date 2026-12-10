class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        # state?: f(i, j) = num of unique paths to reach grid[m-1][n-1] from grid[i][j]
        # choices and their conditions?: move down (f(i + 1, j)) or right(f(i, j + 1)), 
        # base case?: f(m - 1, n - 1) = 1

        cache = {} # (i, j) -> num unique paths

        def f(i, j):
            if (i == m - 1 and j == n - 1):
                return 1

            if i > m - 1 or j > n - 1:
                return 0
            
            if (i, j) in cache:
                return cache[(i, j)]

            cache[(i, j)] = f(i + 1, j) + f(i, j + 1)
            return cache[(i, j)]

        
        return f(0, 0)