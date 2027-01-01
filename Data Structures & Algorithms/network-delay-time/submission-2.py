class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = [[] for _ in range(n + 1)]

        for u, v, w in times:
            adj[u].append((v, w))
        
        dist = [float("inf")] * (n + 1)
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
        
        max_time = max(dist[1:])

        return -1 if max_time == float("inf") else max_time