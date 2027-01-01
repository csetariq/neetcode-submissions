class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        s = []

        for token in tokens:
            if token in "+-*/":
                b, a = s.pop(), s.pop()

                res = 0
                if token == "+":
                    res = a + b
                if token == "-":
                    res = a - b
                if token == "*":
                    res = a * b
                if token == "/":
                    res = int(a / b)
                
                s.append(res)
            else:
                s.append(int(token))
        
        return s[0]
