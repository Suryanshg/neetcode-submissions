class Solution:
    def solve(self, board: List[List[str]]) -> None:
        n_rows = len(board)
        n_cols = len(board[0])

        def dfs(i, j):
            if i < 0 or i >= n_rows or j < 0 or j >= n_cols or board[i][j] != 'O':
                return
            board[i][j] = 'T'
            dfs(i - 1, j)
            dfs(i + 1, j)
            dfs(i, j - 1)
            dfs(i, j + 1)

        # Find cells which are part of non-surrounding regions and mark them 'T'
        for i in range(n_rows):
            for j in range(n_cols):
                if ((i == 0 or i == n_rows - 1) or (j == 0 or j == n_cols - 1)) and board[i][j] == 'O':
                    dfs(i, j)
        
        # Mark all cells which are remaining as 'O' as 'X'
        for i in range(n_rows):
            for j in range(n_cols):
                if board[i][j] == 'O':
                    board[i][j] = 'X'

        # Mark all cells which are 'T' as 'O'
        for i in range(n_rows):
            for j in range(n_cols):
                if board[i][j] == 'T':
                    board[i][j] = 'O'
                

