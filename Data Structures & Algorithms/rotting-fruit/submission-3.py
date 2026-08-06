class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        visited = set()
        fresh = set()
        q = collections.deque()

        def spoil(r, c):
            if (r < 0 or r == ROWS or
                c < 0 or c == COLS or
                (r, c) in visited or
                grid[r][c] != 1):
                return
            
            q.append((r, c))
            visited.add((r, c))
            fresh.remove((r, c))

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    q.append((r, c))
                    visited.add((r, c))
                if grid[r][c] == 1:
                    fresh.add((r, c))
        
        time = 0
        while q and fresh:
            for i in range(len(q)):
                r, c = q.popleft()

                spoil(r - 1, c)
                spoil(r + 1, c)
                spoil(r, c + 1)
                spoil(r, c - 1)
            
            time += 1
        
        if fresh:
            return -1

        return time