class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        t = [[0] * (n + 1) for _ in range(m + 1)]
        t[1][1] = 1

        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if j + 1 <= n:
                    t[i][j + 1] += t[i][j]
                if i + 1 <= m:
                    t[i + 1][j] += t[i][j]
        
        return t[m][n]
