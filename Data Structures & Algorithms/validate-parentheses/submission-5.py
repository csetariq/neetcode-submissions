class Solution:
    def isValid(self, s: str) -> bool:
        m = {"{": "}", "(": ")", "[": "]"}
        stack = []

        for c in s:
            if c in m:
                stack.append(m[c])
            elif not stack or c != stack.pop():
                return False
        
        return not stack
