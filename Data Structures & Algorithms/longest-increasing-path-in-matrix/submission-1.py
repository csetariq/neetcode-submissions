class Solution:
    DIRS = ((0, -1), (0, 1), (-1, 0), (1, 0))
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        m, n = len(matrix), len(matrix[0])

        dist = [[None] * n for _ in range(m)]

        def dfs(r, c):
            if dist[r][c] is not None:
                return dist[r][c]
            
            max_dist = 0
            for dr, dc in self.DIRS:
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and  0 <= nc < n and matrix[nr][nc] > matrix[r][c]:
                    max_dist = max(max_dist, dfs(nr, nc))
            
            dist[r][c] = max_dist + 1
            return dist[r][c]
        
        return max(dfs(r, c) for r in range(m) for c in range(n))