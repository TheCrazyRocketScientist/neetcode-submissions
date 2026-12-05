"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:

        visited = {}

        def dfs(node):

            if node:
                visited[node.val] = Node(val = node.val, neighbors = [])

                for n in node.neighbors:
                    if n.val not in visited:
                        _ = dfs(n)
                    visited[node.val].neighbors.append(visited[n.val])

                return visited[node.val]

            else:
                return None
        
        return dfs(node)
        
