class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        if not heights: return []

        rows, cols = len(heights), len(heights[0])
        pacific_reach = set()
        atlantic_reach = set()

        def dfs(r, c, visit_set, prev_height):
            # Check bounds
            if (r < 0 or c < 0 or r == rows or c == cols or
                (r, c) in visit_set or 
                heights[r][c] < prev_height): # Water can't flow up (reverse flow logic)
                return
            
            visit_set.add((r, c))
            
            # Check all 4 directions
            dfs(r + 1, c, visit_set, heights[r][c])
            dfs(r - 1, c, visit_set, heights[r][c])
            dfs(r, c + 1, visit_set, heights[r][c])
            dfs(r, c - 1, visit_set, heights[r][c])

        # Run DFS for Pacific (Top and Left rows)
        # Run DFS for Atlantic (Bottom and Right rows)
        for c in range(cols):
            dfs(0, c, pacific_reach, heights[0][c])           # Top Row (Pacific)
            dfs(rows - 1, c, atlantic_reach, heights[rows - 1][c]) # Bottom Row (Atlantic)

        for r in range(rows):
            dfs(r, 0, pacific_reach, heights[r][0])           # Left Col (Pacific)
            dfs(r, cols - 1, atlantic_reach, heights[r][cols - 1]) # Right Col (Atlantic)

        # The result is the intersection of both sets
        res = []
        for r in range(rows):
            for c in range(cols):
                if (r, c) in pacific_reach and (r, c) in atlantic_reach:
                    res.append([r, c])
        
        return res