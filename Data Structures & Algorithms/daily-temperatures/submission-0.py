class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)

        result = [0] * n

        stack = []
        for curr_idx in range(n):
            while stack and temperatures[stack[-1]] < temperatures[curr_idx]:
                prev_idx = stack.pop()
                result[prev_idx] = curr_idx - prev_idx
            stack.append(curr_idx)
        
        return result
