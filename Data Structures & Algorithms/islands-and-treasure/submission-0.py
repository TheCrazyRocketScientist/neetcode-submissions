class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:

        def dfs(r,c,d):

            if r in range(0,len(grid)) and c in range(0,len(grid[0])):
                if grid[r][c] <= 0 and d != 0:
                    return
                elif grid[r][c] >= d:
                    grid[r][c] = d
                else:
                    return
                dfs(r-1,c,d+1)
                dfs(r+1,c,d+1)
                dfs(r,c-1,d+1)
                dfs(r,c+1,d+1)
                return
            else:
                return

        for i in range(0,len(grid)):
            for j in range(0,len(grid[0])):
                if grid[i][j] == 0:
                    dfs(i,j,0)
        



        