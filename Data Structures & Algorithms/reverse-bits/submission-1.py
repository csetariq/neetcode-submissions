class Solution:
    def reverseBits(self, n: int) -> int:
        res = 0
        for i in range(32):
            mask = (n >> i) & 1
            if mask:
                res |= mask << (31 - i)
        return res
