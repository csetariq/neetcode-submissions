class Solution:
    def minWindow(self, s: str, t: str) -> str:
        t_count = defaultdict(int)
        for char in t:
            t_count[char] += 1
        
        have, need = 0, sum(1 for x in t_count if x)

        res_len, res_start = float("inf"), 0

        s_count = defaultdict(int)
        l = 0
        for r in range(len(s)):
            char = s[r]

            s_count[char] += 1

            if s_count[char] == t_count[char]:
                have += 1
            
            while have == need:
                if (r - l + 1) < res_len:
                    res_len = r - l + 1
                    res_start = l

                remove = s[l]
                s_count[remove] -= 1
                if s_count[remove] < t_count[remove]:
                    have -= 1
                l += 1
        
        return s[res_start : res_start + res_len] if res_len != float("inf") else ""
            
