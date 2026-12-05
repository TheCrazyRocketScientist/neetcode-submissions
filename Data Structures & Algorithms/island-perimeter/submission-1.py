class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:

        q = deque()
        q.append((0,0))
        visited = set()
        res = 0

        while q:
            curr = q.popleft()
            a,b = curr
            if curr not in visited:
                visited.add((a,b))
                for (i,j) in [(a-1,b),(a+1,b),(a,b-1),(a,b+1)]:
                    if i in range(len(grid)) and j in range(len(grid[0])):
                        q.append((i,j))
                        if grid[a][b] == 1 and grid[i][j] != 1:
                            res += 1
                    else:
                        if grid[a][b] == 1:
                            print((i,j))
                            res += 1

        return res                    


                        
        