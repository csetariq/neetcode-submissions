class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        res = []

        col = set()
        main_diag = set()
        anti_diag = set()

        board = [["."] * n for _ in range(n)]
        def backtrack(r):
            if r == n:
                res.append(["".join(row) for row in board])
                return
            
            for c in range(n):
                if (
                    c not in col
                    and (r - c) not in main_diag
                    and (r + c) not in anti_diag
                ):
                    board[r][c] = "Q"
                    col.add(c)
                    main_diag.add(r - c)
                    anti_diag.add(r + c)

                    backtrack(r + 1)

                    board[r][c] = "."
                    col.remove(c)
                    main_diag.remove(r - c)
                    anti_diag.remove(r + c)
        
        backtrack(0)

        return res
