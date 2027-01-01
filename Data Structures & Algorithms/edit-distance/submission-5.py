class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m, n = len(word1), len(word2)

        memo = [[-1] * (n + 1) for _ in range(m + 1)]

        def f(i, j):
            if i == m:
                return n - j
            if j == n:
                return m - i

            if memo[i][j] != -1:
                return memo[i][j]

            if word1[i] == word2[j]:
                memo[i][j] = f(i + 1, j + 1)
                return memo[i][j]
            else:
                memo[i][j] = 1 + min(f(i + 1, j + 1), f(i + 1, j), f(i, j + 1))
                return memo[i][j]
        
        return f(0, 0)
