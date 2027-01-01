class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        suffix = [1] * (n + 1)
        for i in range(n - 1, -1, -1):
            suffix[i] = suffix[i + 1] * nums[i]
        
        res = [1] * n
        prefix = 1
        for i in range(n):
            res[i] = prefix * suffix[i + 1]
            prefix *= nums[i]
        
        return res
