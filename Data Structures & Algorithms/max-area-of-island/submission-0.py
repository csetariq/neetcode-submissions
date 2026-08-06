class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])

        visited = set()
        maxArea = 0

        def bfs(r, c):
            q = collections.deque()
            area = 0

            q.append((r, c))
            visited.add((r, c))
            area += 1

            while q:
                row, col = q.popleft()
                directions = [[-1, 0], [1, 0], [0, -1], [0, 1]]
                for dr, dc in directions:
                    r , c = row + dr, col + dc
                    if (r in range(rows) and
                        c in range(cols) and
                        (r, c) not in visited and
                        grid[r][c] == 1):
                        q.append((r, c))
                        visited.add((r, c))
                        area += 1
            
            return area

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1 and (r, c) not in visited:
                    area = bfs(r, c)
                    maxArea = max(maxArea, area)
        
        return maxArea
