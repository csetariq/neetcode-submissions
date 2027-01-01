class Solution:
    MAP = ["", "", "abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"]
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
            
        res = []
        path = []
        def backtrack(i):
            if i == len(digits):
                res.append("".join(path))
                return
            
            digit = ord(digits[i]) - ord("0")
            for char in self.MAP[digit]:
                path.append(char)
                backtrack(i + 1)
                path.pop()
        
        backtrack(0)

        return res
        