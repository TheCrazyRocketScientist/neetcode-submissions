class Solution:
    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:

        graph = defaultdict(list)
        in_degree = defaultdict(int)

        if edges == []:
            return [0]

        for u,v in edges:

            in_degree[u] += 1
            in_degree[v] += 1
            graph[v].append(u)
            graph[u].append(v)
        

        q = deque()

        for node in in_degree:
            if in_degree[node] == 1:
                q.append(node)
    
        while q and len(in_degree) > 2:
            for _ in range(len(q)):

                node = q.popleft()
                curr_node = None

                for curr_node in graph[node]:
                    if curr_node in in_degree:
                        in_degree[curr_node] -= 1
                        if in_degree[curr_node] == 1:
                            q.append(curr_node)
                
                del in_degree[node]
                del graph[node]


        print(in_degree)
        print(graph)
        
        return [k for k in in_degree]
