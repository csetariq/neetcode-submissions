class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)

        if n <= 2:
            return cost[0]

        t = cost.copy()

        for i in range((n - 1) - 2, -1, -1):
            t[i] = t[i] + min(t[i + 1], t[i + 2])

        return min(t[0], t[1])
