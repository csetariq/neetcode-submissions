class Solution:
    def climbStairs(self, n: int) -> int:

        def ks(n):
            if n == 0:
                return 1
            if n < 0:
                return 0
            
            return ks(n - 1) + ks(n - 2)
        
        return ks(n)
        