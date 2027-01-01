class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        total = sum(nums)
        
        if abs(target) > total:
            return 0
        
        memo = [[-1] * (total * 2 + 1) for _ in range(len(nums))]

        def f(i, curr):
            if i == len(nums):
                return int(curr == target)
            
            col = curr + total
            if memo[i][col] != -1:
                return memo[i][col]
            
            memo[i][col] = f(i + 1, curr + nums[i]) + f(i + 1, curr - nums[i])
            return memo[i][col]
        
        return f(0, 0)