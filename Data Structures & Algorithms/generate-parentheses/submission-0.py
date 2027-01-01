class Solution:
    def generateParenthesis(self, n: int) -> List[str]:

        res = []
        stack = 0
        path = []

        def backtrack(i, j):
            if i == n and j == n:
                res.append("".join(path))

            nonlocal stack
            if i < n:
                path.append("(")
                stack += 1
                backtrack(i + 1, j)
                path.pop()
                stack -= 1

            if stack:
                path.append(")")
                stack -= 1
                backtrack(i, j + 1)
                path.pop()
                stack += 1

        backtrack(0, 0)

        return res