class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        adj = [[] for _ in range(n)]

        for edge in edges:
            u, v = edge
            adj[u].append(v)
            adj[v].append(u)

        visited = set()
        valid = True
        res = []

        def dfs(node, parent):
            if node in visited:
                nonlocal valid
                valid = False
                return
            
            visited.add(node)
            res.append(node)
            for nei in adj[node]:
                if nei != parent:
                    dfs(nei, node)
            
        dfs(0, -1)
        
        return valid and len(res) == n
        