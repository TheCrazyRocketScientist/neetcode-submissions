class Solution:
    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:
        
        if edges == []:
            return [0]
        elif len(edges) == 1:
            return edges[0]

        q = deque()
        graph = defaultdict(list)
        degree = [0]*n

        for u,v in edges:
            degree[u] += 1
            degree[v] += 1
            graph[v].append(u)
            graph[u].append(v)
        
        for node in range(len(degree)):
            if degree[node] == 1:
                q.append(node)
        

        print(degree)
        print(q)

    
        while q and degree.count(1) < (n-2):

            for _ in range(len(q)):

                node = q.popleft()

                for curr_node in graph[node]:

                    if degree[curr_node] != 1:

                        degree[curr_node] -= 1
                        if degree[curr_node] == 1:
                            q.append(curr_node)
                
        
        return [i for i in range(len(degree)) if degree[i] > 1]
