class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        total = sum(nums)
        
        if abs(target) > total:
            return 0

        if (total + target) % 2:
            return 0
        
        min_target = (total - abs(target)) // 2

        memo = [[-1] * (min_target + 1) for _ in range(len(nums))]

        def f(i, remaining):
            if remaining < 0:
                return 0
            if i == len(nums):
                return int(remaining == 0)
            
            if memo[i][remaining] != -1:
                return memo[i][remaining]
            
            memo[i][remaining] = f(i + 1, remaining) + f(i + 1, remaining - nums[i])
            return memo[i][remaining]
        
        return f(0, min_target)