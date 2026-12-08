class Solution:
    def solve(self, board: List[List[str]]) -> None:
        m = len(board)
        n = len(board[0])

        # Mark all non surrounding 'O' as 'S'
        def mark_safe(i, j):
            if i < 0 or i > m - 1 or j < 0 or j > n - 1 or board[i][j] != 'O':
                return
            board[i][j] = 'S'
            mark_safe(i - 1, j)
            mark_safe(i + 1, j)
            mark_safe(i, j - 1)
            mark_safe(i, j + 1)

        for i in range(m):
            for j in range(n):
                if (i == 0 or i == m - 1 or j == 0 or j == n -1) and board[i][j] == 'O':
                    mark_safe(i, j)

        # Mark all remaining 'O' as 'X' and 'S' as 'O'
        for i in range(m):
            for j in range(n):
                if board[i][j] == 'O':
                    board[i][j] = 'X'
        
        for i in range(m):
            for j in range(n):
                if board[i][j] == 'S':
                    board[i][j] = 'O'
                