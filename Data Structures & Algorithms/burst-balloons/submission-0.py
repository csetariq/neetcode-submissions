class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        nums = [1] + nums + [1]

        n = len(nums)
        memo = [[-1] * n for _ in range(n)]

        def f(l, r):
            if r - l == 1:
                return 0

            if memo[l][r] != -1:
                return memo[l][r]

            max_coins = 0
            for i in range(l + 1, r):
                max_coins = max(max_coins, nums[l] * nums[i] * nums[r] + f(i, r) + f(l, i))
            
            memo[l][r] = max_coins
            return max_coins
        
        return f(0, len(nums) - 1)
