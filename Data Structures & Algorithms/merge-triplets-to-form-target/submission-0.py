class Solution:
    def mergeTriplets(self, triplets: list[list[int]], target: list[int]) -> bool:
        good = set()

        tx, ty, tz = target

        for a, b, c in triplets:
            if a > tx or b > ty or c > tz:
                continue
            
            if a == tx:
                good.add(0)
            if b == ty:
                good.add(1)
            if c == tz:
                good.add(2)
            
            if len(good) == 3:
                return True
        
        return False
