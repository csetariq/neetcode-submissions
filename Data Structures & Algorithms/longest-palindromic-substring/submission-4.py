class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)

        memo = [[None] * n for _ in range(n)]

        def f(l, r):
            if l >= r:
                return True

            if memo[l][r] is not None:
                return memo[l][r]

            memo[l][r] = (s[l] == s[r]) and f(l + 1, r - 1)
            return memo[l][r]

        longest = (1, 0)
        for l in range(len(s)):
            for r in range(l, len(s)):
                if f(l, r):
                    current = (r - l + 1, l)
                    if current > longest:
                        longest = current
        
        length, start = longest
        
        return s[start : start + length]
