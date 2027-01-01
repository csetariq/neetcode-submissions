class Solution:
    def partition(self, s: str) -> List[List[str]]:
        def is_palindrome(l, r):
            while l < r:
                if s[l] != s[r]:
                    return False
                l += 1
                r -= 1
            return True
        
        res = []
        path = []
        def backtrack(start):
            if start == len(s):
                res.append(path.copy())
                return
            
            for r in range(start, len(s)):
                if is_palindrome(start, r):
                    path.append(s[start : r + 1])
                    backtrack(r + 1)
                    path.pop()
        
        backtrack(0)

        return res
            