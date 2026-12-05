class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:

        visited = set()

        def dfs(graph,node):

            if node not in visited:
                visited.add(node)
                for nbr in graph[node]:
                    dfs(graph,nbr)
            return

        graph = defaultdict(list)

        for u,v in edges:
            graph[u].append(v)
            graph[v].append(u)

        res = 0

        for node in range(n):
            if node not in visited:
                dfs(graph,node)
                res += 1
        
        return res


