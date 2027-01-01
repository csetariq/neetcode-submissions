class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        k = 0
        for i in range(len(s)):
            if "0" <= s[i] <= "9":
                k = k * 10 + (ord(s[i]) - ord("0"))
            elif s[i] == "[":
                stack.append(k)
                stack.append("[")
                k = 0
            elif s[i] == "]":
                temp = []
                while stack and stack[-1] != "[":
                    temp.append(stack.pop())

                stack.pop()

                another_k = stack.pop()
                stack.append(another_k * "".join(reversed(temp)))
            else:
                stack.append(s[i])            
            
        return "".join(stack)
