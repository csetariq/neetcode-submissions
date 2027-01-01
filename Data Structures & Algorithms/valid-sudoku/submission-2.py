class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        grids = [set() for _ in range(9)]

        m, n = len(board), len(board[0])
        for r in range(m):
            for c in range(n):
                curr = board[r][c]
                if curr == ".":
                    continue

                if (curr in rows[r] 
                    or curr in cols[c] 
                    or curr in grids[r // 3 * 3 + c // 3]):
                    return False
                
                rows[r].add(curr)
                cols[c].add(curr)
                grids[r // 3 * 3 + c // 3].add(curr)
        
        return True
