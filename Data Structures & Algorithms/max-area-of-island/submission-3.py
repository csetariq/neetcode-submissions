class Solution:
    DIRS = ((0, -1), (0, 1), (-1, 0), (1, 0))
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])

        visited = [[False] * n for _ in range(m)]

        def dfs(r, c):
            visited[r][c] = True

            count = 1
            for dr, dc in self.DIRS:
                nr, nc = r + dr, c + dc
                if (
                    0 <= nr < m
                    and 0 <= nc < n
                    and grid[nr][nc]
                    and not visited[nr][nc]
                ):
                    count += dfs(nr, nc)
            
            return count
        
        return max((dfs(r, c) for r in range(m) for c in range(n) if grid[r][c] and not visited[r][c]), default=0)
