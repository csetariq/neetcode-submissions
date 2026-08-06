class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        if len(nums) == 2:
            return max(nums[0], nums[1])
        
        for i in range(1, len(nums)):
            nums[i] = max(nums[i - 1], nums[i] + (nums[i - 2] if i > 1 else 0))
        
        return nums[-1]
