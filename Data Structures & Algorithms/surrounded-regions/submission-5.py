class Solution:
    def solve(self, board: List[List[str]]) -> None:

        visited = set()

        def bfs(source):


            group = False
            group_visit = set()

            q = deque()
            q.append(source)
            group_visit.add(source)


            dirs = [(-1,0),(1,0),(0,1),(0,-1)]


            while q:

                r,c = q.popleft()

                for r_d,c_d in dirs:

                    r_new = r + r_d
                    c_new = c + c_d

                    if r_new >= 0 and r_new < len(board) and c_new >= 0 and c_new < len(board[0]):

                        if board[r_new][c_new] ==  'O' and (r_new,c_new) not in group_visit:
                            q.append((r_new,c_new))
                            group_visit.add((r_new,c_new))
                    else:
                        group = True

            return group,group_visit
        
        group_nodes = set()

        for i in range(len(board)):

            for j in range(len(board[0])):

                if board[i][j] == 'O' and (i,j) not in visited:

                    res,group_nodes = bfs((i,j))

                    if res == False:
                        for a,b in group_nodes:
                            board[a][b] = 'X'
                    visited.update(group_nodes)

                        

        