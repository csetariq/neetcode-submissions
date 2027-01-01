class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = [0] * 26

        longest = 0
        l = 0
        for r in range(len(s)):
            c = s[r]
            count[ord(c) - ord("A")] += 1

            curr_len = r - l + 1
            if max(count) + k >= curr_len:
                longest = max(longest, curr_len)
            else:
                count[ord(s[l]) - ord("A")] -= 1
                l += 1
            
        return longest