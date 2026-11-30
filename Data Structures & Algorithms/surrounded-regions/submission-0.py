class Solution:
    def solve(self, board: List[List[str]]) -> None:
        m = len(board)
        n = len(board[0])

        # Capture all boundary regions and convert to 'S' (safe)
        def dfs(i, j):
            if i < 0 or i >= m or j < 0 or j >= n or board[i][j] != "O":
                return
            board[i][j] = 'S'
            dfs(i - 1, j)
            dfs(i + 1, j)
            dfs(i, j + 1)
            dfs(i, j - 1)

        
        for i in range(m):
            for j in range(n):                
                if board[i][j] == 'O' and (i in (0 , m - 1)) or (j in (0, n - 1)):
                    dfs(i, j)


        # Walk thru all cells and mark everything 'O' as 'X'
        for i in range(m):
            for j in range(n):
                if board[i][j] == 'O':
                    board[i][j] = 'X'

        
        # Walk thru all cells and mark everything 'S' as 'O'
        for i in range(m):
            for j in range(n):
                if board[i][j] == 'S':
                    board[i][j] = 'O'