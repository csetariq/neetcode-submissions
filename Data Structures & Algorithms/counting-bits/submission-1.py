class Solution:
    def countBits(self, n: int) -> List[int]:
        def _count(i):
            i = (i & 0x55555555) + ((i >> 1) & 0x55555555)
            i = (i & 0x33333333) + ((i >> 2) & 0x33333333)
            i = (i & 0x0f0f0f0f) + ((i >> 4) & 0x0f0f0f0f)
            i = (i & 0x00ff00ff) + ((i >> 8) & 0x00ff00ff)
            i = (i & 0x0000ffff) + ((i >> 16) & 0x0000ffff)

            return i
        
        return [_count(i) for i in range(n + 1)]