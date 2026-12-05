class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        def dfs(r,c):
            if r in range(0,len(grid)) and c in range(0,len(grid[0])) and grid[r][c] == "1":
             grid[r][c] = "0"
             dfs(r-1,c)
             dfs(r+1,c)
             dfs(r,c-1)
             dfs(r,c+1)
            else:
                return
        
        islands = 0

        for i in range(0,len(grid)):
            for j in range(0,len(grid[0])):
                if(grid[i][j] == "1"):
                    dfs(i,j)
                    islands += 1
        return islands