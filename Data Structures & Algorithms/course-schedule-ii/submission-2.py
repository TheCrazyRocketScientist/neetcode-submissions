class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        
        order = []
        q = deque()

        def traverse_dag(in_degree,dag):

            for node in range(len(in_degree)):
                if in_degree[node] == 0:
                    q.append(node)

            while q:
                node = q.popleft()

                if node not in order:
                    order.append(node)
                    for n in dag[node]:

                        in_degree[n] -= 1
                        if in_degree[n] == 0:
                            q.append(n)
            return

        graph = defaultdict(list)
        in_degree = [0]*numCourses

        for course,pr in prerequisites:

            if course not in graph[pr]:
                graph[pr].append(course)

        for course,pr in prerequisites:
                in_degree[course] += 1
            
        traverse_dag(in_degree,graph)
        if (len(order) == numCourses):
            return order
        else:
            return []