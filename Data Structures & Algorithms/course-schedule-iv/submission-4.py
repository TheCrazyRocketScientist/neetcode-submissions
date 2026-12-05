class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:

        def kahn(graph,in_degree):

            q = deque()
            preq = defaultdict(set)

            for i in range(len(in_degree)):
                if in_degree[i] == 0:
                    q.append(i)
            
            while q:
                n = q.popleft()

                for nbr in graph[n]:

                    in_degree[nbr] -= 1
                    preq[nbr].add(n)
                    preq[nbr].update(preq[n])
                    
                    if in_degree[nbr] == 0:
                        q.append(nbr)
            return preq

        res = []
        graph = defaultdict(list)
        in_degree = [0]*numCourses

        for pr,course in prerequisites:
            if course not in graph[pr]:
                graph[pr].append(course)
                in_degree[course] += 1
        
        preq = (kahn(graph,in_degree))

        for pr, course in queries:
            if pr in preq[course]:
                res.append(True)
            else:
                res.append(False)
        return res