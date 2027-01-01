class Solution:
    DIRS = ((0, 1), (1, 0), (0, -1), (-1, 0))
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        m, n = len(matrix), len(matrix[0])

        current_dir = 0

        visited = [[False] * n for _ in range(m)]

        res = []

        def dfs(r, c):
            visited[r][c] = True
            res.append(matrix[r][c])

            nonlocal current_dir
            dr, dc = self.DIRS[current_dir]
            nr, nc = r + dr, c + dc

            if not (
                0 <= nr < m
                and 0 <= nc < n
                and not visited[nr][nc]
            ):
                current_dir += 1
                current_dir %= len(self.DIRS)
                dr, dc = self.DIRS[current_dir]
                nr, nc = r + dr, c + dc
            
            if (
                0 <= nr < m
                and 0 <= nc < n
                and not visited[nr][nc]
            ):
                dfs(nr, nc)

        dfs(0, 0)

        return res
