class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last_seen = {}

        res = 0
        l = 0
        for r in range(len(s)):
            c = s[r]
            if c in last_seen and last_seen[c] >= l:
                l = last_seen[c] + 1
                
            last_seen[c] = r
            res = max(res, r - l + 1)
        
        return res
