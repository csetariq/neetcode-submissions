class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        V = len(points)

        vis = [False] * V

        cost = 0
        min_heap = [(0, 0)]
        while min_heap:
            weight_to_u, u_index = heapq.heappop(min_heap)

            if vis[u_index]:
                continue
            
            vis[u_index] = True
            cost += weight_to_u

            u = points[u_index]
            for v_index in range(V):
                if u_index != v_index and not vis[v_index]:
                    v = points[v_index]
                    weight_to_v = abs(u[0] - v[0]) + abs(u[1] - v[1])
                    heapq.heappush(min_heap, (weight_to_v, v_index))
        
        return cost
        