class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = [[] for _ in range(n + 1)]

        for u, v, w in times:
            adj[u].append((w, v))
        
        min_dist = [float("inf")] * (n + 1)
        min_dist[k] = 0
        min_heap = [(0, k)]

        while min_heap:
            curr_dist, u = heapq.heappop(min_heap)

            if curr_dist > min_dist[u]:
                continue
            
            for dist, v in adj[u]:
                if curr_dist + dist < min_dist[v]:
                    min_dist[v] = curr_dist + dist
                    heapq.heappush(min_heap, (min_dist[v], v))
        
        max_time = max(min_dist[1:])

        return -1 if max_time == float("inf") else max_time