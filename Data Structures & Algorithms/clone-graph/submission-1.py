"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
            
        new = {}
        visited = set()

        def dfs(u):
            if u in visited:
                return
            
            visited.add(u)

            copy = Node(u.val)
            new[u] = copy

            for v in u.neighbors:
                if v not in visited:
                    dfs(v)
                copy.neighbors.append(new[v])

            return copy
        
        return dfs(node)