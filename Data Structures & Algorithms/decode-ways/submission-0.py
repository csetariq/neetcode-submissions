class Solution:
    def numDecodings(self, s: str) -> int:
        memo = [-1] * len(s)

        def f(i):
            if i == len(s):
                return 1

            if memo[i] != -1:
                return memo[i]

            ways = 0
            if s[i] != '0':
                ways += f(i + 1)
                if i + 2 <= len(s) and 1 <= int(s[i : i+2]) <= 26:
                    ways += f(i + 2)
            
            memo[i] = ways
            return ways
        
        return f(0)
