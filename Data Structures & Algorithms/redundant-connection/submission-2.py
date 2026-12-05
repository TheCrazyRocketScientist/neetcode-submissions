class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:

        def has_path(graph,u,v):

            q = deque()
            q.append(u)

            visited = set()
            visited.add(u)

            while q:

                curr = q.popleft()

                if curr == v:
                    return True
                for nbr in graph[curr]:
                    if nbr not in visited:
                        q.append(nbr)
                        visited.add(nbr)


            return False
        
        graph = defaultdict(list)

        for u,v in edges:
            if u in graph and v in graph and has_path(graph,u,v):
                return [u,v]

            graph[u].append(v)
            graph[v].append(u)
        
        return []








