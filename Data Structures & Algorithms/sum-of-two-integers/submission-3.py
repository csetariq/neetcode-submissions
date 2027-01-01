class Solution:
    def getSum(self, a: int, b: int) -> int:
        MASK = 0xffffffff

        s, c = (a ^ b) & MASK, ((a & b) << 1) & MASK
        while c:
            temp = (s ^ c) & MASK
            c = ((s & c) << 1) & MASK
            s = temp
        return s if s <= 0x7fffffff else ~(s ^ MASK)