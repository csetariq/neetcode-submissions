class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        
        visited = set()

        def dfs(u, res):
            visited.add(u)
            res.append(u)

            for v in adj[u]:
                if v not in visited:
                    dfs(v, res)
            
            return res
        
        ans = 0
        for u in range(n):
            if u not in visited:
                if dfs(u, []):
                    ans += 1
        
        return ans
