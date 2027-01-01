class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = [[] for _ in range(n + 1)]

        for u, v, w in times:
            adj[u].append((v, w))
            # adj[v].append((u, w))
        
        dist = [float("inf")] * (n + 1)

        dist[k] = 0
        min_heap = [(0, k)]

        while min_heap:
            curr_dist, u = heapq.heappop(min_heap)

            if dist[u] < curr_dist:
                continue

            for v, w in adj[u]:
                if curr_dist + w < dist[v]:
                    dist[v] = curr_dist + w
                    heapq.heappush(min_heap, (dist[v], v))
        
        max_time = max(dist[1:])

        return max_time if max_time != float("inf") else -1
