class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)

        memo = [[None] * n for _ in range(n)]
        def f(i, j):
            if i == j:
                return True
            if j == i + 1:
                return s[i] == s[j]
            
            if memo[i][j] is not None:
                return memo[i][j]

            memo[i][j] = s[i] == s[j] and f(i + 1, j - 1)
            return memo[i][j]

        
        return sum(f(i, j) for i in range(n) for j in range(i, n))