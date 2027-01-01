class Solution:
    INF = 10**9
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = [[] for _ in range(n + 1)]

        for u, v, w in times:
            adj[u].append((v, w))
        
        dist = [self.INF] * (n + 1)
        dist[k] = 0

        settled = 0
        min_heap = [(0, k)]
        while min_heap:
            curr_dist, u = heapq.heappop(min_heap)

            if curr_dist > dist[u]:
                continue

            settled += 1
            if settled == n:
                return curr_dist
            
            for v, w in adj[u]:
                if dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w
                    heapq.heappush(min_heap, (dist[v], v))
        
        return -1