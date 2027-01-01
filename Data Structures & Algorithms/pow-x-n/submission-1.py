class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n == 0:
            return 1.0
        
        if n < 0:
            x = 1 / x
            n = -n

        res, exp = 1.0, n
        while exp:
            if exp & 1:
                res *= x
            x *= x
            exp >>= 1
        
        return res
