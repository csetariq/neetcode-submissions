class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)

        prefix_max = [0] * n
        for i in range(1, n):
            prefix_max[i] = max(prefix_max[i - 1], height[i - 1])
        
        suffix_max = [0] * n
        for i in range(n - 2, -1, -1):
            suffix_max[i] = max(suffix_max[i + 1], height[i + 1])
        
        total = 0
        for i in range(n):
            trapped = min(prefix_max[i], suffix_max[i]) - height[i]
            if trapped > 0:
                total += trapped
        
        return total
