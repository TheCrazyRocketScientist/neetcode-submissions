class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:

        res = []
        graph = defaultdict(list)

        def traverse_dag(graph,root,target):
            visited = set()
            visited.add(root)
            q = deque([root])
            while q:
                node = q.popleft()

                if node == target:
                    return True

                for nbr in graph[node]:
                    if nbr not in visited:
                        visited.add(node)
                        q.append(nbr)

            return False


        for pr,course in prerequisites:
            if course not in graph[pr]:
                graph[pr].append(course)
        
        for pr,course in queries:
            res.append(traverse_dag(graph,pr,course))

        return res