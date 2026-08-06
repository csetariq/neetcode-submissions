class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        
        dp = [[False] * n for _ in range(n)]

        ai, al = 0, 0
        for l in range(n - 1, -1, -1):
            for r in range(l, n):
                if s[l] == s[r] and ((r - l) <= 2 or dp[l + 1][r - 1]):
                    dp[l][r] = True
                    if (r - l + 1) > al:
                        ai = l
                        al = r - l + 1

        return s[ai : ai + al]

        
        
        
