class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        n, m = len(word1), len(word2)
        dp = [[-1] * m for _ in range(n)]

        def f(i, j):
            if i < 0:
                return j + 1
            if j < 0:
                return i + 1
            if dp[i][j] != -1:
                return dp[i][j]

            if word1[i] == word2[j]:
                dp[i][j] = f(i - 1, j - 1)
                return 0 + dp[i][j]
            
            ins = f(i, j - 1)
            rem = f(i - 1, j)
            rep = f(i - 1, j - 1)

            dp[i][j] = 1 + min(ins, rem, rep)
            return dp[i][j]
        
        return f(n - 1, m - 1)
