class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])

        fresh = set()
        q = deque()
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    fresh.add((r, c))
                if grid[r][c] == 2:
                    q.append((r, c))
        
        def spoil(r, c):
            if (r in range(ROWS) and 
                c in range(COLS) and
                grid[r][c] == 1):
                grid[r][c] = 2
                q.append((r, c))
                fresh.remove((r, c))
        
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