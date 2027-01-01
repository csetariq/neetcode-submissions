class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)

        dp = [[False] * (n + 1) for _ in range(n + 1)]

        longest = (1, 0)
        for l in range(n - 1, -1, -1):
            for r in range(1, n):
                dp[l][r] = s[l] == s[r]
                if (r - l) >= 2:
                    dp[l][r] &= dp[l + 1][r - 1]
                if s[l] == s[r] and ((r - l) <= 2 or dp[l + 1][r - 1]):
                    dp[l][r] = True
                    current = (r - l + 1, l)
                    longest = max(longest, current)
        
        length, start = longest
        return s[start : start + length]