class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_water = 0

        l, r = 0, len(heights) - 1
        while l < r:
            a, b = heights[l], heights[r]

            max_water = max(max_water, (r - l) * min(a, b))

            if heights[l] > heights[r]:
                r -= 1
            else:
                l += 1
        
        return max_water
