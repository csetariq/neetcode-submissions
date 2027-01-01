class Solution:
    INT_MIN = -(2 ** 31)
    INT_MAX = 2 ** 31 - 1

    def reverse(self, x: int) -> int:
        res = 0

        if x == self.INT_MIN:
            return 0

        sign = -1 if x < 0 else 1
        x = abs(x)

        while x:
            digit = x % 10
            x = x // 10

            if res > self.INT_MAX // 10 or res == self.INT_MAX // 10 and digit > 7:
                return 0
            
            res = res * 10 + digit

        return res * sign
