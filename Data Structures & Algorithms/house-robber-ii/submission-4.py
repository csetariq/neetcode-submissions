class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
            
        def _rob(arr):
            memo = [-1] * len(arr)
            def f(i):
                if i < 0:
                    return 0
                if i == 0:
                    return arr[i]
                if memo[i] != -1:
                    return memo[i]
                
                memo[i] = max(arr[i] + f(i - 2), f(i - 1))
                return memo[i]
            
            return f(len(arr) - 1)
        
        return max(_rob(nums[1:]), _rob(nums[:-1]))
