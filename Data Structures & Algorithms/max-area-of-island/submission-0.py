class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:

        def dfs(r,c):
            res = 0
            if r in range(0,len(grid)) and c in range(0,len(grid[0])) and grid[r][c] == 1:
             grid[r][c] = 0
             res += 1
             res += dfs(r-1,c)
             res += dfs(r+1,c)
             res += dfs(r,c-1)
             res += dfs(r,c+1)
             return res
            else:
                return 0
        
        max_area = 0

        for i in range(0,len(grid)):
            for j in range(0,len(grid[0])):
                if(grid[i][j] == 1):
                    max_area = max(dfs(i,j),max_area)
        return max_area