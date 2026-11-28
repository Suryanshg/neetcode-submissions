class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        n_rows = len(grid)
        n_cols = len(grid[0])

        max_area = 0
        for i in range(n_rows):
            for j in range(n_cols):
                if grid[i][j] == 1:
                    area = 0
                    q = deque()
                    q.append([i, j])
                    grid[i][j] = 0
                    while q:
                        r, c = q.popleft()
                        area += 1
                        for dr, dc in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
                            row = r + dr
                            col = c + dc
                            if 0 <= row < n_rows and 0 <= col < n_cols and grid[row][col] == 1:
                                grid[row][col] = 0
                                q.append([row, col])
                    max_area = max(max_area, area)
                    
        return max_area