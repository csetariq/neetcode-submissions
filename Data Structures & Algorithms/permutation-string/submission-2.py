class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1_count, s2_count = [0] * 26, [0] * 26

        for c in s1:
            s1_count[ord(c) - ord("a")] += 1
        
        l = 0
        need, have = sum(1 for count in s1_count if count), 0
        for r in range(len(s2)):
            c = s2[r]
            ordinal = ord(c) - ord("a")
            s2_count[ordinal] += 1

            if s2_count[ordinal] == s1_count[ordinal]:
                have += 1

            if r >= len(s1):
                c = s2[l]
                ordinal = ord(c) - ord("a")
                s2_count[ordinal] -= 1

                if s2_count[ordinal] + 1 == s1_count[ordinal]:
                    have -= 1
                    
                l += 1
            
            if need == have:
                return True
        
        return False
