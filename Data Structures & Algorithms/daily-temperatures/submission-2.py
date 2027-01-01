class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)

        stack = []
        for curr_idx in range(len(temperatures)):
            while stack and temperatures[stack[-1]] < temperatures[curr_idx]:
                prev_idx = stack[-1]
                res[prev_idx] = curr_idx - prev_idx
                stack.pop()
            stack.append(curr_idx)
        
        return res
