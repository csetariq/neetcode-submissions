class Solution:
    PACIFIC, ATLANTIC = 0b1, 0b10
    BOTH = PACIFIC | ATLANTIC

    DIRS = ((0, -1), (0, 1), (-1, 0), (1, 0))
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        m, n = len(heights), len(heights[0])

        state = [[0] * n for _ in range(m)]

        def bfs(seed_row, seed_col, state_mask):
            q = deque()

            for c in range(n):
                q.append((seed_row, c))
                state[seed_row][c] |= state_mask
            
            for r in range(m):
                q.append((r, seed_col))
                state[r][seed_col] |= state_mask

            while q:
                r, c = q.popleft()

                for dr, dc in self.DIRS:
                    nr, nc = r + dr, c + dc

                    if (
                        0 <= nr < m
                        and 0 <= nc < n
                        and heights[r][c] <= heights[nr][nc]
                        and not (state[nr][nc] & state_mask)

                    ):
                        q.append((nr, nc))
                        state[nr][nc] |= state_mask
        
        bfs(0, 0, self.PACIFIC)
        bfs(m - 1, n - 1, self.ATLANTIC)

        return [[r, c] for r in range(m) for c in range(n) if state[r][c] == self.BOTH]