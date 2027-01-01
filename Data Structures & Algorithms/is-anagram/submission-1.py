class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        s_count = [0] * 26
        for a, b in zip(s, t):
            s_count[ord(a) - ord('a')] += 1
            s_count[ord(b) - ord('a')] -= 1
        
        return all(count == 0 for count in s_count)
