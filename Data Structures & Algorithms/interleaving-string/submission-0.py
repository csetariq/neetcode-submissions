class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        m, n = len(s1), len(s2)

        if m + n != len(s3):
            return False

        memo = [[None] * (n + 1) for _ in range(m + 1)]
        
        def f(i, j):
            if i == m and j == n:
                return True
            
            if memo[i][j] is not None:
                return memo[i][j]

            possible = False
            if i < m and s1[i] == s3[i + j]:
                possible |= f(i + 1, j)
            if j < n and s2[j] == s3[i + j]:
                possible |= f(i, j + 1)
            
            memo[i][j] = possible
            return possible
        
        return f(0, 0)
