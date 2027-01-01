class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        m, n = len(s), len(p)
        memo = [[None] * (n + 1) for _ in range(m + 1)]

        def f(i, j):
            if j == 0:
                return i == 0

            if memo[i][j] is not None:
                return memo[i][j]

            if p[j - 1] == "*":
                zero = f(i, j - 2)
                one_or_more = (
                    i > 0
                    and (s[i - 1] == p[j - 2] or p[j - 2] == ".")
                    and f(i - 1, j)
                )
                memo[i][j] = zero or one_or_more
            else:
                memo[i][j] = (
                    i > 0
                    and (s[i - 1] == p[j - 1] or p[j - 1] == ".")
                    and f(i - 1, j - 1)
                )

            return memo[i][j]
        
        return f(m, n)
