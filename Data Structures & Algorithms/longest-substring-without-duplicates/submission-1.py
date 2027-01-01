class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0

        visited = set()

        res = 0
        l = 0
        for r in range(len(s)):
            c = s[r]
            if c in visited:
                while c in visited:
                    visited.remove(s[l])
                    l += 1
            visited.add(c)
            res = max(res, r - l + 1)
        
        return res
