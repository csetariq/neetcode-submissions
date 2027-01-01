class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) > n - 1:
            return False

        adj = [[] for _ in range(n)]

        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        vis = [False] * n

        q = deque([(0, -1)])
        vis[0] = True

        while q:
            u, parent = q.popleft()

            for v in adj[u]:
                if not vis[v]:
                    q.append((v, u))
                    vis[v] = True
                elif v != parent:
                    return False
        
        return sum(vis) == n
        