class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)

        suffix = [0] * (n + 1)
        suffix[n - 1] = height[n - 1]
        for i in range(n - 2, -1, -1):
            suffix[i] = max(suffix[i + 1], height[i])
        
        max_water = 0
        prefix = 0
        for i, val in enumerate(height):
            effective_height = min(prefix, suffix[i + 1])
            if val < effective_height:
                max_water += effective_height - val
            prefix = max(prefix, val)
        
        return max_water
        