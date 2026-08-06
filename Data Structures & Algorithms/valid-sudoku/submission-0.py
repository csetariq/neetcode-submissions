class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        r = defaultdict(set)
        c = defaultdict(set)
        s = defaultdict(set)

        for i in range(9):
            for j in range(9):
                if board[i][j] == ".":
                    continue
                
                if (board[i][j] in r[i] or
                    board[i][j] in c[j] or
                    board[i][j] in s[self.box(i, j)]):
                    return False
                r[i].add(board[i][j])
                c[j].add(board[i][j])
                s[self.box(i, j)].add(board[i][j])
            
        return True
                
    def box(self, i, j):
        return (i // 3) * 3 + (j // 3)

                
            
