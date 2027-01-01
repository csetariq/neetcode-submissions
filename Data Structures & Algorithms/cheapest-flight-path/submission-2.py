class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        adj = [[] for _ in range(n)]
        for u, v, w in flights:
            adj[u].append((v, w))

        dist = [float("inf")] * n
        dist[src] = 0

        q = deque([(src, 0)])
        level = 0

        while q and level <= k:
            for _ in range(len(q)):
                u, curr_cost = q.popleft()

                for v, w in adj[u]:
                    if curr_cost + w < dist[v]:
                        dist[v] = curr_cost + w
                        q.append((v, dist[v]))
            level += 1

        return dist[dst] if dist[dst] != float("inf") else -1