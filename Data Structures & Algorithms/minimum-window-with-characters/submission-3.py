class Solution:
    def minWindow(self, s: str, t: str) -> str:
        t_count = defaultdict(int)
        for c in t:
            t_count[c] += 1

        have, need = 0, len(t_count)

        min_window = (len(s) + 1, 0)

        s_count = defaultdict(int)

        l = 0
        for r in range(len(s)):
            c = s[r]
            s_count[c] += 1

            if s_count[c] == t_count[c]:
                have += 1
            
            while have == need:
                if (r - l + 1) < min_window[0]:
                    min_window = (r - l + 1, l)
                
                s_count[s[l]] -= 1
                if s_count[s[l]] < t_count[s[l]]:
                    have -= 1

                l += 1
        
        length, start = min_window
        return s[start:start + length] if length != len(s) + 1 else ""
