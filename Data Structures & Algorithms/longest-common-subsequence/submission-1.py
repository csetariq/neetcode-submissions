class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        n, m = len(text1), len(text2)

        memo = [[-1] * (m  + 1) for _ in range(n + 1)]

        def f(i, j):
            if i == 0 or j == 0:
                return 0
            if memo[i][j] != -1:
                return memo[i][j]

            if text1[i - 1] == text2[j - 1]:
                memo[i][j] = 1 + f(i - 1, j - 1)
            else:
                memo[i][j] = max(f(i - 1, j), f(i, j - 1))
                
            return memo[i][j]

        return f(n, m)
        