class Solution:
    def countBits(self, n: int) -> List[int]:
        def _count(i):
            c = 0
            while i:
                i &= i - 1
                c += 1
            
            return c
        
        return [_count(i) for i in range(n + 1)]