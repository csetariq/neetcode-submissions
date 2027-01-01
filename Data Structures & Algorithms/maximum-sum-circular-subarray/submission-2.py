class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        max_sum, min_sum = float("-inf"), float("inf")
        curr_sum = 0
        for num in nums:
            if curr_sum < 0:
                curr_sum = 0
            curr_sum += num
            if curr_sum > max_sum:
                max_sum = curr_sum
        
        curr_sum = 0
        for num in nums:
            if curr_sum > 0:
                curr_sum = 0
            curr_sum += num
            if curr_sum < min_sum:
                min_sum = curr_sum
        if min_sum == sum(nums):
            return max_sum
        return max(max_sum, sum(nums) - min_sum)
