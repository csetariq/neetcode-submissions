class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        n = len(heights)
        stack = []

        max_area = 0
        for curr_idx in range(n + 1):
            curr_h = heights[curr_idx] if curr_idx < n else 0

            while stack and heights[stack[-1]] > curr_h:
                h = heights[stack.pop()]
                left_min = stack[-1] if stack else -1

                width = curr_idx - left_min - 1
                area = width * h

                max_area = max(max_area, area)

            stack.append(curr_idx)

        return max_area
