class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        for pos, spd in sorted((pos, spd) for pos, spd in zip(position, speed)):
            eta = (target - pos) / spd
            while stack and stack[-1] <= eta:
                stack.pop()
            stack.append(eta)
        
        return len(stack)