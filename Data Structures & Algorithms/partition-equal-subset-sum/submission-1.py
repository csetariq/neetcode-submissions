class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2:
            return False
        
        memo = [[None] * (total + 1) for _ in range(len(nums))]

        def f(i, remaining):
            if remaining == 0:
                return True
            
            if i == len(nums) or remaining < 0:
                return False

            if memo[i][remaining] is not None:
                return memo[i][remaining]

            pick = f(i + 1, remaining - nums[i])
            skip = f(i + 1, remaining)
            memo[i][remaining] = pick or skip

            return memo[i][remaining]
        
        return f(0, total // 2)
