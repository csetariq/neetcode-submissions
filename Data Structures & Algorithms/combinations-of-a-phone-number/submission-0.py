class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        res = []
        letters = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz",
        }

        def dfs(i, c):
            if i == len(digits):
                res.append(c)
                return
            
            for l in letters[digits[i]]:
                dfs(i + 1, c + l)
        
        if digits:
            dfs(0, "")

        return res