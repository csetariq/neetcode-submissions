class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1_count, s2_count = [0] * 26, [0] * 26

        for c in s1:
            s1_count[ord(c) - ord("a")] += 1
        
        l = 0
        for r in range(len(s2)):
            c = s2[r]

            s2_count[ord(c) - ord("a")] += 1

            if r >= len(s1):
                c = s2[l]
                s2_count[ord(c) - ord("a")] -= 1
                l += 1
            
            if s1_count == s2_count:
                return True
        
        return False
        