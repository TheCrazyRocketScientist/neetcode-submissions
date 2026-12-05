from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        q = deque()
        fresh_items = 0
        
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    q.append((r, c))
                elif grid[r][c] == 1:
                    fresh_items += 1
        
        minutes = 0

        while q and fresh_items > 0:
            for _ in range(len(q)):
                row, col = q.popleft()
                
                directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
                for dr, dc in directions:
                    r, c = row + dr, col + dc
                    
                    if (r in range(rows) and c in range(cols) and
                        grid[r][c] == 1):
                        
                        grid[r][c] = 2  
                        fresh_items -= 1
                        q.append((r, c))
            
            minutes += 1
            
        return minutes if fresh_items == 0 else -1