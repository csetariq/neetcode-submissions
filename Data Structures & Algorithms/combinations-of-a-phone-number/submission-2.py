class Solution:
    MAP = ["", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"]
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
        
        digits_num = [ord(digit) - ord("0") for digit in digits]

        res = []
        path = []
        def backtrack(start):
            if start == len(digits_num):
                res.append("".join(path))
                return
            
            digit = digits_num[start]
            for char in self.MAP[digit]:
                path.append(char)
                backtrack(start + 1)
                path.pop()
        
        backtrack(0)

        return res
        