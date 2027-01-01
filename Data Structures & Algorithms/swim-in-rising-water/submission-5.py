class Solution:
    DIRS = ((0, -1), (0, 1), (-1, 0), (1, 0))
    def swimInWater(self, grid: List[List[int]]) -> int:
        n = len(grid)

        dist = [[float("inf")] * n for _ in range(n)]
        dist[0][0] = grid[0][0]

        min_heap = [(grid[0][0], 0, 0)]
        while min_heap:
            curr_dist, r, c = heapq.heappop(min_heap)

            if r == n - 1 and c == n - 1:
                return curr_dist
                
            if curr_dist > dist[r][c]:
                continue
            
            for dr, dc in self.DIRS:
                nr, nc = r + dr, c + dc
                if (
                    0 <= nr < n
                    and 0 <= nc < n
                ):
                    new_dist = max(curr_dist, grid[nr][nc])
                    if new_dist < dist[nr][nc]:
                        dist[nr][nc] = new_dist
                        heapq.heappush(min_heap, (new_dist, nr, nc))
        
        return dist[n - 1][n - 1]
