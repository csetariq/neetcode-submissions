class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = [0] * 26

        max_freq = 0
        l = 0
        for r in range(len(s)):
            c = s[r]
            count[ord(c) - ord("A")] += 1
            max_freq = max(max_freq, count[ord(c) - ord("A")])

            curr_len = r - l + 1
            if curr_len - max_freq > k:
                count[ord(s[l]) - ord("A")] -= 1
                l += 1
            
        return len(s) - l