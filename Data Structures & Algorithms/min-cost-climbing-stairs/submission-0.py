class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        
        def ks(i):
            if i == n or i == n + 1:
                return 0
            
            return cost[i] + min(ks(i + 1), ks(i + 2))
        
        return min(ks(0), ks(1))
        