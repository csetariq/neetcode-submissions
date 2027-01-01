class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def canComplete(k):
            hours = 0
            for pile in piles:
                hours += math.ceil(pile / k)
                if hours > h:
                    return False
            
            return True
        
        l, r = 1, max(piles) + 1
        while l < r:
            mid = l + (r - l) // 2

            if canComplete(mid):
                r = mid
            else:
                l = mid + 1
        
        return l
