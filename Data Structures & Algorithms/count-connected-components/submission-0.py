class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        
        visited = set()

        def dfs(u, res):
            if u in visited:
                return
            
            visited.add(u)
            res.append(u)

            for v in adj[u]:
                dfs(v, res)
        
        ans = 0
        for u in range(n):
            res = []
            dfs(u, res)

            if res:
                ans += 1
        
        return ans
