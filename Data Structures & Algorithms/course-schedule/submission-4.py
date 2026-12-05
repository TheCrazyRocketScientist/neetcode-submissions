from collections import deque

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        visited = set()
        q = deque()

        def traverse_dag(in_degree,dag):

            for node in in_degree:
                if in_degree[node] == 0:
                    q.append(node)

            while q:
                node = q.popleft()

                if node not in visited:
                    visited.add(node)
                    for n in dag[node]:

                        in_degree[n] -= 1
                        if in_degree[n] == 0:
                            q.append(n)
            return

        graph = defaultdict(list)
        in_degree = defaultdict(int)

        for c in range(numCourses):
            in_degree[c] = 0

        for course,pr in prerequisites:

            if course not in graph[pr]:
                graph[pr].append(course)
                in_degree[course] += 1
                                
        if(graph != []):
            traverse_dag(in_degree,graph)
            if (len(visited) == numCourses):
                return True
            else:
                return False
        else:
            return False
