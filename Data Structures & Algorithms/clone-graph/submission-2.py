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

        def dfs(u):
            if u in new:
                return new[u]
            
            copy = Node(u.val)
            new[u] = copy

            for v in u.neighbors:
                copy.neighbors.append(dfs(v))

            return copy
        
        return dfs(node)