class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        m, n = len(s), len(p)
        memo = [[None] * (n + 1) for _ in range(m + 1)]

        def f(i, j):
            if i < 0 and j < 0:
                return True
            elif j < 0:
                return False
            elif i < 0:
                if p[j] == "*":
                    return f(i, j - 2)
                return False

            if memo[i][j] is not None:
                return memo[i][j]

            if p[j] == ".":
                memo[i][j] = f(i - 1, j - 1)
                return memo[i][j]

            elif p[j] == "*":
                zero = f(i, j - 2)
                one = (s[i] == p[j - 1] or p[j - 1] == ".") and (f(i - 1, j) or f(i - 1, j - 2))
                memo[i][j] = zero or one
                return memo[i][j]
            else:
                memo[i][j] = s[i] == p[j] and f(i - 1, j - 1)
                return memo[i][j]
        
        return f(len(s) - 1, len(p) - 1)