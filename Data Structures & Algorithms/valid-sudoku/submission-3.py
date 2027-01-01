class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        rows = [0] * 9
        cols = [0] * 9
        boxes = [0] * 9

        for r in range(9):
            for c in range(9):
                if board[r][c] == ".":
                    continue
                
                mask = 1 << (int(board[r][c]) - 1)
                box_idx = (r // 3) * 3 + c // 3

                if rows[r] & mask or cols[c] & mask or boxes[box_idx] & mask:
                    return False
                
                rows[r] |= mask
                cols[c] |= mask
                boxes[box_idx] |= mask
        
        return True