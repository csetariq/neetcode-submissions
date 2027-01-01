class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n = len(s)

        last_seen = {}
        max_len = 0

        l = 0
        for r in range(n):
            c = s[r]
            
            if c in last_seen and last_seen[c] >= l:
                l = last_seen[c] + 1
            
            max_len = max(max_len, r - l + 1)

            last_seen[c] = r
        
        return max_len
