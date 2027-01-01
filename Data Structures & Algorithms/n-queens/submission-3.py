class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        res = []

        col = set()
        ld = set()
        rd = set()

        board = [["."] * n for _ in range(n)]
        def backtrack(r):
            if r == n:
                res.append(["".join(row) for row in board])
                return
            
            for c in range(n):
                if (
                    c not in col
                    and (r - c) not in ld
                    and (r + c) not in rd
                ):
                    board[r][c] = "Q"
                    col.add(c)
                    ld.add(r - c)
                    rd.add(r + c)

                    backtrack(r + 1)

                    board[r][c] = "."
                    col.remove(c)
                    ld.remove(r - c)
                    rd.remove(r + c)
        
        backtrack(0)

        return res
