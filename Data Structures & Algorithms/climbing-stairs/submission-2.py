class Solution:
    def climbStairs(self, n: int) -> int:

        t = [0] * (n + 1)
        t[0] = 1
        
        for i in range(n):
            t[i + 1] += t[i]
            if i + 2 <= n:
                t[i + 2] += t[i]
        
        return t[n]
        