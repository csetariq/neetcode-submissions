class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)

        dp = [[False] * n for _ in range(n)]

        for i in range(n - 1, -1, -1):
            for j in range(i, n):
                if i == j:
                    dp[i][j] = True
                    continue
                if j == i + 1:
                    dp[i][j] = s[i] == s[j]
                    continue
                
                dp[i][j] = s[i] == s[j] and dp[i + 1][j - 1]
        
        return sum(dp[i][j] for i in range(n) for j in range(i, n))