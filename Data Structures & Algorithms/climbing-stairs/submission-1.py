class Solution:
    def climbStairs(self, n: int) -> int:

        memo = {}
        def ks(n):
            if n == 0:
                return 1
            if n < 0:
                return 0
            if n in memo:
                return memo[n]
            
            memo[n] = ks(n - 1) + ks(n - 2)
            return memo[n]
        
        return ks(n)
        