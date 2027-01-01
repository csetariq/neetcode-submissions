class Solution:
    DIRS = ((0, -1), (0, 1), (-1, 0), (1, 0))
    def solve(self, board: List[List[str]]) -> None:
        m, n = len(board), len(board[0])

        q = deque()
        for r in (0, m - 1):
            for c in range(n):
                if board[r][c] == "O":
                    q.append((r, c))
        for r in range(m):
            for c in (0, n - 1):
                if board[r][c] == "O":
                    q.append((r, c))
        
        while q:
            r, c = q.popleft()

            board[r][c] = "T"

            for dr, dc in self.DIRS:
                nr, nc = r + dr, c + dc
                if 0 <= nr < m and 0 <= nc < n and board[nr][nc] == "O":
                    q.append((nr, nc))
        
        for r in range(m):
            for c in range(n):
                if board[r][c] == "O":
                    board[r][c] = "X"
                elif board[r][c] == "T":
                    board[r][c] = "O"
        