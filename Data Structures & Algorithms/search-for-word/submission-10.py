class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])
        
        def backtrack(r, c, k):
            # Success: we've matched every character in the word
            if k == len(word):
                return True
            
            # Failure: Out of bounds, wrong character, or already visited
            if (r < 0 or r >= rows or 
                c < 0 or c >= cols or 
                board[r][c] != word[k]):
                return False

            # Mark the choice: temporarily change the board to avoid 'visited' set
            temp = board[r][c]
            board[r][c] = '#'
            
            # Explore neighbors: Up, Down, Left, Right
            # We use 'or' to short-circuit as soon as we find a match
            res = (backtrack(r + 1, c, k + 1) or
                   backtrack(r - 1, c, k + 1) or
                   backtrack(r, c + 1, k + 1) or
                   backtrack(r, c - 1, k + 1))
            
            # Backtrack: Restore the original character for other paths
            board[r][c] = temp
            
            return res

        for i in range(rows):
            for j in range(cols):
                # Optimization: only start backtracking if the first letter matches
                if board[i][j] == word[0]:
                    if backtrack(i, j, 0):
                        return True
        return False