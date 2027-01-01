class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        def atoi(s):
            i = 0
            for c in s:
                i = i * 10 + ord(c) - ord("0")
            return i
        
        return str(atoi(num1) * atoi(num2))