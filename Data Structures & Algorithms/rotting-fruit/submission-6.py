class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        level = []
        n_rows = len(grid)
        n_cols = len(grid[0])
        num_fresh = 0

        for i in range(n_rows):
            for j in range(n_cols):
                if grid[i][j] == 1:
                    num_fresh += 1
                elif grid[i][j] == 2:
                    level.append([i, j])

        minutes = 0

        while level:
            next_level = []
            for i, j in level:
                for di, dj in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
                    r = i + di
                    c = j + dj
                    if 0 <= r < n_rows and 0 <= c < n_cols and grid[r][c] == 1:
                        grid[r][c] = 2
                        next_level.append([r, c])
                        num_fresh -= 1
            if next_level:
                minutes += 1
            level = next_level
        
        return minutes if num_fresh == 0 else -1