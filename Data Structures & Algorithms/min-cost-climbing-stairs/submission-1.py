class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        
        memo = {}
        def ks(i):
            if i == n or i == n + 1:
                return 0
            
            if i in memo:
                return memo[i]
            
            memo[i] = cost[i] + min(ks(i + 1), ks(i + 2))
            return memo[i]
        
        return min(ks(0), ks(1))
