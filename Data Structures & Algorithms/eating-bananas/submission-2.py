class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def canComplete(k):
            return sum(math.ceil(pile / k) for pile in piles) <= h
        
        l, r = 1, max(piles) + 1
        while l < r:
            mid = l + (r - l) // 2

            if canComplete(mid):
                r = mid
            else:
                l = mid + 1
        
        return l
