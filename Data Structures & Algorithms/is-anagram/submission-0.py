class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        os, ot = {}, {}

        for i in range(len(s)):
            os[s[i]] = 1 + os.get(s[i], 0)
            ot[t[i]] = 1 + ot.get(t[i], 0)
        
        for c in os:
            if os[c] != ot.get(c, 0):
                return False
        
        return True

