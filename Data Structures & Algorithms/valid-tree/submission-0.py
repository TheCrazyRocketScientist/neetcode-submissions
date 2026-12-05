class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:

        if(len(edges) != n - 1):
            return False

        graph = defaultdict(list)

        for node in range(n):
            graph[node] = []

        for u,v in edges:
            graph[u].append(v)
            graph[v].append(u)
                
        q = deque()
        q.append(0) 

        visited = set()

        while q:

            node = q.popleft()

            if node not in visited:
                visited.add(node)

                for nbr in graph[node]:
                    q.append(nbr)

        return len(visited) == n
