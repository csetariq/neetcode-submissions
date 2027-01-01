class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        nse_stack = []

        max_rect = 0
        for i, val in enumerate(heights):
            while nse_stack and heights[nse_stack[-1]] > val:
                curr = nse_stack.pop()
                left = nse_stack[-1] if nse_stack else -1
                right = i
                max_rect = max(max_rect, heights[curr] * (right - left - 1))
            nse_stack.append(i)
        
        right = len(heights)
        while nse_stack:
            curr = nse_stack.pop()
            left = nse_stack[-1] if nse_stack else -1
            max_rect = max(max_rect, heights[curr] * (right - left - 1))

        return max_rect
