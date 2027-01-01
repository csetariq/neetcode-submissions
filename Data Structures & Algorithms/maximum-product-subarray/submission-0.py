class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        dp_min = [float("inf")] * (len(nums) + 1)
        dp_max = [float("-inf")] * (len(nums) + 1)

        dp_min[0] = 1
        dp_max[0] = 1

        for i in range(1, len(nums) + 1):
            c1 = nums[i - 1]
            c2 = nums[i - 1] * dp_min[i - 1]
            c3 = nums[i - 1] * dp_max[i - 1]

            dp_min[i] = min(c1, c2, c3)
            dp_max[i] = max(c1, c2, c3)
        
        return max(max(dp_min[i], dp_max[i]) for i in range(1, len(nums) + 1))
        
