class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        etas = []

        for pos, spd in sorted(zip(position, speed)):
            etas.append((target - pos) / spd)
        
        stack = []
        for eta in etas:
            while stack and stack[-1] <= eta:
                stack.pop()
            stack.append(eta)
        
        return len(stack)
            