
class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:

        res = []
        visited = set()
        graph = defaultdict(list)

        
        def search_nodes(result,source,target):
            
            visited.add(source)
            for nbr,val in graph[source]:
                if nbr == target:
                    result *= val
                    visited.clear()
                    return result
                if nbr not in visited:
                    visited.add(nbr)
                    result *= val
                    b = search_nodes(result,nbr,target)
                    if b != -1:
                        return b 
                    result /= val
            return -1
        

        for eqn,val in zip(equations,values):
            a,b = eqn
            inverse = (1/val)
            graph[a].append((b,float(val)))
            graph[b].append((a,inverse))

        print(graph)

        for a,b in queries:

            if a not in graph or b not in graph:
                res.append(-1)
            elif a == b:
                res.append(1)
            else:
                res.append(search_nodes(1,a,b))  
        
    
        return res