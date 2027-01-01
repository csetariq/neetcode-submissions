class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        dp = [None] * len(nums)

        dp[0] = (nums[0], nums[0])
        for i in range(1, len(nums)):
            val = nums[i]
            prev_min, prev_max = dp[i - 1]
            choices = (val, val * prev_min, val * prev_max)

            dp[i] = (min(choices), max(choices))        
        return max(curr_max for _, curr_max in dp)
        
