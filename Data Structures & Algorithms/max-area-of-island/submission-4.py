class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        n_rows = len(grid)
        n_cols = len(grid[0])
        max_area = 0

        def dfs(i, j):
            if i < 0 or i >= n_rows or j < 0 or j >= n_cols:
                return 0

            if grid[i][j] == 0:
                return 0

            grid[i][j] = 0            

            return 1 + dfs(i + 1, j) + dfs(i - 1, j) + dfs(i, j + 1) + dfs(i, j - 1)

        
        for i in range(n_rows):
            for j in range(n_cols):
                if grid[i][j] == 1:
                    area = dfs(i, j)
                    max_area = max(max_area, area)

        return max_area

