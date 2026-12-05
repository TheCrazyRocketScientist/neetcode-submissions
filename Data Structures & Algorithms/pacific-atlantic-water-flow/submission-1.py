class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        
        def bfs(start_pos):

            q = deque()
            visited = set()
            dirs  = [(0,1),(0,-1),(1,0),(-1,0)]

            for pos in start_pos:
                q.append(pos)
                visited.add(pos)
            
            while q:

                r,c = q.popleft()

                for r_d,c_d in dirs:
                    
                    new_r = r_d + r
                    new_c = c_d + c

                    if new_r >= 0 and new_r < len(heights) and new_c >= 0 and new_c < len(heights[0]):
                        if(heights[new_r][new_c] >= heights[r][c]) and (new_r,new_c) not in visited:
                            q.append((new_r,new_c))
                            visited.add((new_r,new_c))

            return visited
        
        pacific = []
        atlantic = []
        
        for i in range(len((heights[0]))):
            pacific.append((0,i))
            atlantic.append((len(heights)-1,i))

        for i in range(len(heights)):
            pacific.append((i,0))
            atlantic.append((i,len(heights[0])-1))
        
        pacific_set = bfs(pacific)
        atlantic_set = bfs(atlantic)

        res = pacific_set.intersection(atlantic_set)

        res = [list(x) for x in res]
        
        return res


