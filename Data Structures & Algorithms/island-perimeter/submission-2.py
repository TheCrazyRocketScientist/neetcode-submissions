class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        res = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1:
                    for (a,b) in [(i-1,j),(i+1,j),(i,j-1),(i,j+1)]:
                        if a not in range(len(grid)):
                            res += 1
                            continue
                        if b not in range(len(grid[0])):
                            res += 1
                            continue
                        if grid[a][b] != 1:
                            res += 1
                            continue
        return res
                    

                    
