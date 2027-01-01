class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        curr_max, global_max = float("-inf"), float("-inf")
        for num in nums:
            curr_max = max(curr_max + num, num)
            global_max = max(global_max, curr_max)
        
        return global_max
