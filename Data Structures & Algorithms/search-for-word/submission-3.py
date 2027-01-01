class Solution:
    DIRS = ((0, -1), (0, 1), (-1, 0), (1, 0))
    def exist(self, board: List[List[str]], word: str) -> bool:
        m, n = len(board), len(board[0])

        if len(word) > m * n:
            return False
            
        visited = [[False] * n for _ in range(m)]

        def dfs(r, c, i):
            if i == len(word) - 1:
                return True


            visited[r][c] = True
            for dr, dc in self.DIRS:
                nr, nc = r + dr, c + dc
                if (
                    0 <= nr < m
                    and 0 <= nc < n
                    and board[nr][nc] == word[i + 1]
                    and not visited[nr][nc]
                ):
                    if dfs(nr, nc, i + 1):
                        return True
            visited[r][c] = False

            return False
        
        for r in range(m):
            for c in range(n):
                if board[r][c] == word[0] and dfs(r, c, 0):
                    return True
        
        return False
