class Solution:
    def solve(self, board: List[List[str]]) -> None:
        if not board: return 
        
        ROWS, COLS = len(board), len(board[0])

        def dfs(r, c):
            # If out of bounds or NOT an 'O', stop
            if r < 0 or c < 0 or r >= ROWS or c >= COLS or board[r][c] != "O":
                return
            
            # Mark as Safe (using "T" for Temporary)
            board[r][c] = "T"
            
            # Visit neighbors
            dfs(r+1, c)
            dfs(r-1, c)
            dfs(r, c+1)
            dfs(r, c-1)

        # 1. SCAN BORDERS ONLY
        for r in range(ROWS):
            for c in range(COLS):
                # If we are on the border AND it's an 'O'
                if (r == 0 or r == ROWS-1 or c == 0 or c == COLS-1) and board[r][c] == "O":
                    dfs(r, c)

        # 2. FLIP EVERYTHING
        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == "O":
                    board[r][c] = "X"  # Captured (wasn't connected to border)
                elif board[r][c] == "T":
                    board[r][c] = "O"  # Safe (was connected to border)