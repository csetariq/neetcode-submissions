class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        total = sum(nums)
        memo = [[-1] * (total * 2 + 1) for _ in range(len(nums))]

        def f(i, curr):
            if i == len(nums):
                return int(curr == target)
            
            if memo[i][curr] != -1:
                return memo[i][curr]
            
            memo[i][curr] = f(i + 1, curr + nums[i]) + f(i + 1, curr - nums[i])
            return memo[i][curr]
        
        return f(0, 0)