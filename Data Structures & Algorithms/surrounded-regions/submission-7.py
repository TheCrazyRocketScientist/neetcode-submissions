class Solution:
    def solve(self, board: List[List[str]]) -> None:

        def bfs(sources):

            q = deque()
            visited = set()

            dirs = [(1,0),(-1,0),(0,1),(0,-1)]
            
            for s in sources:
                q.append(s)
            
            while q:

                r,c = q.popleft()


                if (r,c) not in visited and board[r][c] != 'X':

                    visited.add((r,c))

                    for r_d,c_d in dirs:

                        r_new = r+r_d
                        c_new = c+c_d

                        if r_new >= 0 and r_new < len(board) and c_new >= 0 and c_new < len(board[0]):

                            q.append((r_new,c_new))
        
            return visited
    
        safe_nodes = set()
        start = []

        last_row = len(board)
        last_col = len(board[0])

        for i in range(last_col):
            start.append((0,i))
            start.append((last_row-1,i))
        
        for i in range(last_row):
            start.append((i,0))
            start.append((i,last_col-1))
        
        safe_nodes = bfs(start)

        for i in range(len(board)):
            for j in range(len(board[0])):
                if (i,j) not in safe_nodes:
                    board[i][j] = 'X'

        



                    


