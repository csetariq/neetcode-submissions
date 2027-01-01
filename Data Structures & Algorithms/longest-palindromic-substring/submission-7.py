class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)

        prev = [False] * n

        longest = (1, 0)
        for l in range(n - 1, -1, -1):
            curr = [False] * n
            for r in range(l + 1, n):
                if s[l] == s[r] and ((r - l) <= 2 or prev[r - 1]):
                    curr[r] = True
                    current = (r - l + 1, l)
                    longest = max(longest, current)
            prev = curr
        
        length, start = longest
        return s[start : start + length]